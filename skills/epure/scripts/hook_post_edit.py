#!/usr/bin/env python3
"""Claude Code PostToolUse hook: scan a file right after Edit/Write.

Reads the hook JSON on stdin, takes tool_input.file_path, and:
  * prose (.md .mdx .txt): runs slop_scan; reports residue/staging hits and
    the density index when it exceeds EPURE_MAX_INDEX (default 15)
  * UI source (.html .css .jsx .tsx .vue .svelte .astro): runs ui_scan and
    reports strong fingerprints (severity 3)
Feedback goes to Claude through stderr with exit code 2 (the edit already
happened; nothing is blocked). Silent exit 0 otherwise.

Settings (env): EPURE_MAX_INDEX, EPURE_PATHS (comma-separated path
prefixes to watch, default: everything), EPURE_OFF=1 to disable.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

PROSE = {".md", ".mdx", ".markdown", ".txt"}
UI = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}
SKIP_PARTS = {"node_modules", ".git", "dist", "build", "vendor", ".claude"}


def main() -> int:
    if os.environ.get("EPURE_OFF") == "1":
        return 0
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    path = (payload.get("tool_input") or {}).get("file_path") or ""
    p = Path(path)
    if not path or not p.is_file():
        return 0
    try:  # skip generated/vendored folders, judged relative to the project root
        rel_parts = p.resolve().relative_to(Path(payload.get("cwd") or os.getcwd()).resolve()).parts
    except ValueError:
        rel_parts = (p.parent.name,)
    if any(part in SKIP_PARTS for part in rel_parts):
        return 0
    watch = [w.strip() for w in os.environ.get("EPURE_PATHS", "").split(",") if w.strip()]
    if watch and not any(str(p).startswith(w) or str(p.resolve()).startswith(str(Path(w).resolve())) for w in watch):
        return 0
    ext = p.suffix.lower()
    lines: list[str] = []
    if ext in PROSE:
        from slop_scan import scan_file

        rep = scan_file(str(p), "auto")
        limit = float(os.environ.get("EPURE_MAX_INDEX", "15"))
        strong = [f for f in rep["findings"] if f["weight"] >= 3]
        if strong or rep["index"] > limit:
            lines.append(f"epure: {p.name} index {rep['index']} (limit {limit}), {len(strong)} strong tell(s).")
            for f in strong[:6]:
                lines.append(f"  {f['block']} {f['loc']}: {f['label']} — {f['excerpt'][:80]}")
            if rep["hotspots"]:
                lines.append("  hotspots: " + ", ".join(rep["hotspots"][:8]))
            lines.append("  Fix with /epure (surgical retouches, no new facts) before calling the work done.")
    elif ext in UI:
        from ui_scan import scan

        rep = scan([str(p)])
        strong = [f for f in rep["findings"] if f["severity"] >= 3]
        if strong:
            lines.append(f"epure: {p.name} has {len(strong)} strong UI slop fingerprint(s).")
            for f in strong[:6]:
                lines.append(f"  l.{f['line']}: {f['label']} — {f['fix']}")
            lines.append("  Check against the brief; see /epure, UI review mode.")
    if lines:
        print("\n".join(lines), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
