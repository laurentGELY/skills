#!/usr/bin/env python3
"""Static scan of UI source for AI-default design tells ("UI slop").

Scans .html .htm .css .scss .jsx .tsx .js .ts .vue .svelte .astro files (or a
directory) for the visual fingerprints of generated interfaces: purple/violet
gradients, gradient text, coloured glows, overused fonts, eyebrow labels,
emoji icons, bounce easing, one radius everywhere, off-grid spacing, too many
font sizes, pale grey text, plus the visible copy (generic CTAs, hero
clichés, placeholders, chatbot residue, buzzwords) through the text rules.

It reads source only. Rendered checks (real contrast, overflow, hierarchy,
alignment) need a screenshot or a browser: see references/ui-review.md.
If Node is available, `npx impeccable detect <dir|url>` (Apache-2.0) adds
62 deterministic rules, including rendered-page ones.

Usage:
    python3 ui_scan.py PATH [PATH...] [--format md|json] [--no-copy]
"""
from __future__ import annotations

import argparse
import colorsys
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from text_rules import RULES, UI_COPY  # noqa: E402

EXTS = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".astro", ".mdx"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out", "coverage", "vendor", ".turbo", ".cache"}
I = re.IGNORECASE

# (id, severity 1-3, regex, label, fix, ref)
LINE_RULES = [
    ("gradient-text", 3, r"bg-clip-text|background-clip:\s*text|-webkit-background-clip:\s*text", "Gradient text", "Solid colour for text; let one element carry the accent.", "UI-S1"),
    ("tw-ai-gradient", 3, r"(?=.*gradient)(?=.*\b(?:from|via|to)-(?:purple|violet|indigo|fuchsia)-\d)", "Purple/violet Tailwind gradient", "Solid surfaces; if a gradient is wanted, two close tones from the brand palette.", "UI-S1"),
    ("coloured-glow", 2, r"shadow-(?:purple|violet|indigo|fuchsia|cyan|sky|blue|pink|emerald|lime)-\d{3}|box-shadow:\s*0(?:px)?\s+0(?:px)?\s+\d+px(?:\s+\d+px)?\s*(?:#(?!000)|rgba?\((?!0,\s*0,\s*0))|drop-shadow-\[0_0", "Coloured glow / halo", "Neutral, offset shadow only where elevation means something.", "UI-S1"),
    ("glassmorphism", 1, r"backdrop-blur|backdrop-filter:\s*blur", "Glassmorphism (frosted panel)", "Keep only where content behind must stay visible.", "UI-S1"),
    ("radial-halo", 1, r"radial-gradient\(", "Radial halo / spotlight background", "Remove decorative washes; use space and type for focus.", "UI-S1"),
    ("eyebrow-label", 2, r"\buppercase\b[^\"'`\n]*\btracking-(?:wide|wider|widest|\[)|text-transform:\s*uppercase[^}\n]*letter-spacing", "Eyebrow / kicker label (tracked uppercase)", "Delete, or make it real navigation (breadcrumb, category link).", "UI-S2"),
    ("tight-tracking", 1, r"tracking-tighter|letter-spacing:\s*-0\.(?:0[5-9]|[1-9])", "Extreme negative tracking", "Tighten display type optically, not by default.", "UI-S2"),
    ("italic-serif-display", 1, r"\b(?:Fraunces|Playfair(?: Display)?|Instrument Serif|Newsreader|Recoleta|Cormorant)\b", "Fashionable display serif", "Fine if chosen for the brief; a reflex choice reads as a template.", "UI-S2"),
    ("overused-font", 1, r"(?=.*(?:font-family|fonts\.googleapis|next/font|@fontsource|font-\[|fontFamily))(?=.*\b(?:Inter|Roboto|Poppins|Geist|Plus Jakarta Sans|Space Grotesk|Manrope|DM Sans|Outfit)\b)", "Default-everywhere font", "Pick a face for this product, or own the default on purpose (DESIGN.md).", "UI-S2"),
    ("numbered-markers", 1, r">\s*0[1-9]\s*<|[\"'`]0[1-9][\"'`]", "01 / 02 / 03 markers", "Only for a real sequence (steps, timeline).", "UI-S3"),
    ("arrow-cta", 1, r"(?:→|&rarr;|-&gt;)\s*</(?:a|button|Link)>|>[^<]{1,40}\s(?:→|&rarr;)\s*<", "Arrow appended to CTA", "Let the label say where it goes.", "UI-S3"),
    ("middot-meta", 1, r"\w\s·\s[^·\n<]{1,40}\s·\s\w", "Meta string joined with middle dots", "Use real structure (labels, columns) if the data matters.", "UI-S3"),
    ("thin-border-wide-shadow", 1, r"\bborder\b[^\"'`\n]*\bshadow-(?:lg|xl|2xl)\b|\bshadow-(?:lg|xl|2xl)\b[^\"'`\n]*\bborder\b", "Hairline border + wide shadow on every card", "One elevation cue, used where hierarchy needs it.", "UI-S3"),
    ("grid-bg", 1, r"bg-\[linear-gradient\(to_right|background-size:\s*\d+px\s+\d+px", "Decorative grid background", "Leave the surface plain unless the grid means something.", "UI-S1"),
    ("bounce", 2, r"animate-bounce|animation:[^;}\n]*\b(?:bounce|elastic|wobble|jello)\b|@keyframes\s+(?:bounce|elastic|wobble|jello)|cubic-bezier\([^)]*(?:\b1\.[1-9]|-0\.[1-9])", "Bounce / elastic easing", "Ease-out (quart/expo), 150–250 ms, on user-triggered motion only.", "UI-S4"),
    ("pulse-dot", 1, r"animate-ping|animate-pulse", "Pulsing dot / pulse", "Only for genuinely live data.", "UI-S4"),
    ("marquee", 2, r"<marquee|animate-marquee|@keyframes\s+marquee|animate-scroll\b", "Marquee / auto-scrolling strip", "Static list; motion must answer the user.", "UI-S4"),
    ("pale-grey-text", 1, r"\btext-(?:gray|slate|zinc|neutral|stone)-(?:300|400)\b", "Pale grey text", "Body text must pass WCAG AA (4.5:1). Verify on render.", "UI-K6"),
    ("emoji-icon", 2, r">\s*[\U0001F300-\U0001FAFF☀-➿⭐✅❌]️?\s*<|[\"'`][\U0001F300-\U0001FAFF☀-➿⭐✅❌]️?[\"'`]", "Emoji used as icon", "Real icon set (one family, one stroke) or no icon.", "UI-S3"),
]
LINE_COMPILED = [(r, re.compile(r[2], I)) for r in LINE_RULES]

HEX = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
RGB = re.compile(r"rgba?\(\s*(\d{1,3})[\s,]+(\d{1,3})[\s,]+(\d{1,3})")
PX = re.compile(r"(?:padding|margin|gap|inset|top|left|right|bottom)[\w-]*:\s*([^;}\n]+)", I)
TW_SPACING = re.compile(r"\b(?:p|px|py|pt|pb|pl|pr|m|mx|my|mt|mb|ml|mr|gap|space-[xy])-\[(\d+(?:\.\d+)?)px\]")
FONT_PX = re.compile(r"font-size:\s*(\d+(?:\.\d+)?)(px|rem)", I)
TW_TEXT = re.compile(r"\btext-(xs|sm|base|lg|xl|[2-9]xl|\[\d+(?:\.\d+)?(?:px|rem)\])\b")
TW_RADIUS = re.compile(r"\brounded(?:-(?:none|sm|md|lg|xl|2xl|3xl|full|\[[^\]]+\]))?\b")
VISIBLE = re.compile(r">([^<>{}]{2,200})<|(?:placeholder|aria-label|title|alt)=\"([^\"]{2,200})\"")
COMMENT = re.compile(r"<!--.*?-->|/\*.*?\*/", re.S)

COPY_RULES = [(r, re.compile(r[4], I | re.M)) for r in UI_COPY + [x for x in RULES if x[2] in ("residue", "staging", "promo", "vocabulary", "inflation")]]


def to_hls(color: str):
    m = HEX.fullmatch(color)
    if m:
        h = color[1:]
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    else:
        m = RGB.match(color)
        if not m:
            return None
        r, g, b = (min(int(x), 255) / 255 for x in m.groups())
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return h * 360, l, s


def colours(line: str):
    out = [m.group(0) for m in HEX.finditer(line)]
    out += [m.group(0) for m in RGB.finditer(line)]
    return [(c, to_hls(c)) for c in out if to_hls(c)]


def iter_files(paths):
    for p in map(Path, paths):
        if p.is_dir():
            for f in p.rglob("*"):
                if f.suffix.lower() in EXTS and not any(part in SKIP_DIRS for part in f.parts):
                    yield f
        elif p.suffix.lower() in EXTS:
            yield p


def scan(paths, with_copy=True) -> dict:
    findings = []
    agg = defaultdict(Counter)
    files = list(iter_files(paths))
    for f in files:
        text = f.read_text(encoding="utf-8", errors="replace")
        nocomment = COMMENT.sub(lambda m: "\n" * m.group(0).count("\n"), text)
        for ln, line in enumerate(nocomment.splitlines(), 1):
            if "slop-ignore" in line:
                continue
            for (rid, sev, _rx, label, fix, ref), rx in LINE_COMPILED:
                if rx.search(line):
                    findings.append({"file": str(f), "line": ln, "rule": rid, "severity": sev, "label": label, "fix": fix, "ref": ref, "excerpt": line.strip()[:120]})
            low = line.lower()
            if "gradient" in low:
                hues = colours(line)
                if any(235 <= h <= 300 and s > 0.3 and 0.25 < l < 0.8 for _c, (h, l, s) in hues):
                    findings.append({"file": str(f), "line": ln, "rule": "css-ai-gradient", "severity": 3, "label": "Purple/violet gradient (CSS)",
                                     "fix": "Solid surfaces or two close brand tones.", "ref": "UI-S1", "excerpt": line.strip()[:120]})
            if re.search(r"background|bg-\[", low):
                for c, (h, l, s) in colours(line):
                    if l > 0.9 and 25 <= h <= 55 and 0.2 <= s <= 0.75:
                        findings.append({"file": str(f), "line": ln, "rule": "cream-surface", "severity": 1, "label": "Warm cream page surface",
                                         "fix": "Current 'tasteful AI' default; keep only if the brand asks for it.", "ref": "UI-S1", "excerpt": c})
            for c, (h, l, s) in colours(line):
                if 10 <= h <= 25 and 0.45 <= s <= 0.75 and 0.5 <= l <= 0.7:
                    agg["terracotta"][c] += 1
            for m in PX.finditer(line):
                for v in re.findall(r"(\d+(?:\.\d+)?)px", m.group(1)):
                    agg["spacing_px"][float(v)] += 1
            for v in TW_SPACING.findall(line):
                agg["spacing_px"][float(v)] += 1
            for size, unit in FONT_PX.findall(line):
                agg["font_sizes"][f"{size}{unit}"] += 1
            for t in TW_TEXT.findall(line):
                agg["font_sizes"][f"text-{t}"] += 1
            for r_ in TW_RADIUS.findall(line):
                agg["radius"][r_] += 1
            if re.search(r"fade-in-up|animate-fade|data-aos|whileInView|initial=\{\{\s*opacity:\s*0", line):
                agg["entrance_anim"]["count"] += 1
        if with_copy and f.suffix.lower() in {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".mdx"}:
            for m in VISIBLE.finditer(nocomment):
                s = (m.group(1) or m.group(2) or "").strip()
                if not s or not re.search(r"[A-Za-zÀ-ÿ]{3}", s) or re.search(r"[=;(){}]|=>|\bconst\b|\breturn\b", s):
                    continue
                ln = nocomment.count("\n", 0, m.start()) + 1
                for (rid, _lang, cat, w, _rx, label, hint, ref), rx in COPY_RULES:
                    if rx.search(s):
                        findings.append({"file": str(f), "line": ln, "rule": rid, "severity": min(3, w), "label": f"Copy: {label}",
                                         "fix": hint, "ref": ref, "excerpt": s[:120]})

    # ---------------------------------------------------------------- aggregates
    stats = {"files": len(files)}
    sp = agg["spacing_px"]
    if sum(sp.values()) >= 6:
        off = sum(n for v, n in sp.items() if v % 4 != 0 and v not in (1, 2))
        ratio = off / sum(sp.values())
        stats["spacing_off_4px_grid"] = f"{ratio:.0%}"
        if ratio > 0.3:
            findings.append({"file": "(all)", "line": 0, "rule": "off-grid-spacing", "severity": 2, "label": "Spacing off the 4/8 px grid",
                             "fix": "Every margin/padding/gap a multiple of 8 (4 for tight UI).", "ref": "UI-K3",
                             "excerpt": ", ".join(f"{v:g}px×{n}" for v, n in sp.most_common(8))})
    fs = agg["font_sizes"]
    stats["distinct_font_sizes"] = len(fs)
    if len(fs) > 7:
        findings.append({"file": "(all)", "line": 0, "rule": "no-type-scale", "severity": 2, "label": f"{len(fs)} distinct font sizes",
                         "fix": "One type scale (ratio ~1.2–1.333), 5–6 sizes max.", "ref": "UI-K4", "excerpt": ", ".join(k for k, _ in fs.most_common(10))})
    rad = agg["radius"]
    if sum(rad.values()) >= 10:
        top, n = rad.most_common(1)[0]
        stats["radius_top"] = f"{top} {n}/{sum(rad.values())}"
        if n / sum(rad.values()) > 0.8 and len(rad) <= 2:
            findings.append({"file": "(all)", "line": 0, "rule": "one-radius", "severity": 1, "label": "One border-radius on everything",
                             "fix": "Radius follows hierarchy (container > card > control).", "ref": "UI-S3", "excerpt": f"{top} ×{n}"})
    if agg["entrance_anim"]["count"] >= 4:
        findings.append({"file": "(all)", "line": 0, "rule": "entrance-everywhere", "severity": 2, "label": "Entrance animation on every section",
                         "fix": "One orchestrated moment; motion that answers the user.", "ref": "UI-K10", "excerpt": f"{agg['entrance_anim']['count']} occurrences"})
    if agg["terracotta"]:
        stats["terracotta_accents"] = sum(agg["terracotta"].values())
    return {"stats": stats, "findings": findings}


def render(rep: dict) -> str:
    out = ["## UI slop scan (static)", ""]
    out.append("- " + ", ".join(f"{k}={v}" for k, v in rep["stats"].items()))
    sev = Counter(f["severity"] for f in rep["findings"])
    out.append(f"- findings: {len(rep['findings'])} (strong ×{sev[3]}, notable ×{sev[2]}, weak ×{sev[1]})")
    out.append("")
    if not rep["findings"]:
        out.append("No static tell found. Still do the visual pass (references/ui-review.md).")
        return "\n".join(out)
    by_rule = defaultdict(list)
    for f in rep["findings"]:
        by_rule[(f["severity"], f["label"], f["fix"], f["ref"])].append(f)
    out.append("| Sev | Pattern | Where (first 3) | Fix | Ref |")
    out.append("|---|---|---|---|---|")
    for (s, label, fix, ref), items in sorted(by_rule.items(), key=lambda kv: (-kv[0][0], -len(kv[1]))):
        where = "; ".join(f"{Path(i['file']).name}:{i['line']} `{i['excerpt'][:50].replace('|', '/')}`" for i in items[:3])
        more = f" (+{len(items) - 3})" if len(items) > 3 else ""
        out.append(f"| {s} | {label} ×{len(items)} | {where}{more} | {fix} | {ref} |")
    out.append("")
    out.append("_Static signals only. Confirm on a rendered screenshot; the brief can legitimately ask for any of these._")
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--no-copy", action="store_true", help="skip visible-copy checks")
    a = ap.parse_args()
    rep = scan(a.paths, with_copy=not a.no_copy)
    if a.format == "json":
        json.dump(rep, sys.stdout, ensure_ascii=False, indent=1)
        print()
    else:
        print(render(rep))
    return 0


if __name__ == "__main__":
    sys.exit(main())
