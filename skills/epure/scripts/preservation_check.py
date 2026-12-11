#!/usr/bin/env python3
"""Check that a rewrite kept the facts of the original, and added none.

Compares "anchors" between ORIGINAL and REWRITE (any format extract_text.py
reads): numbers with their unit, percentages, dates, URLs, e-mails,
quoted passages, inline code, acronyms and capitalised names.

  missing  = anchors present in the original but absent from the rewrite
             (a dropped fact, unless a pattern required cutting it)
  added    = anchors present in the rewrite only
             (a possible invented fact: check every one)

Usage:
    python3 preservation_check.py ORIGINAL REWRITE [--format md|json] [--strict]
--strict exits 1 when anything is missing or added.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_text import extract  # noqa: E402

MONTHS = r"(?:janvier|f[ée]vrier|mars|avril|mai|juin|juillet|ao[ûu]t|septembre|octobre|novembre|d[ée]cembre|january|february|march|april|may|june|july|august|september|october|november|december|jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec)\.?"
PATTERNS = {
    "url": r"https?://[^\s)>\]]+",
    "email": r"[\w.+-]+@[\w-]+\.[\w.-]+",
    "date": rf"\b\d{{1,2}}(?:er)?\s+{MONTHS}(?:\s+\d{{4}})?\b|\b{MONTHS}\s+\d{{1,2}}(?:,\s*\d{{4}})?\b|\b\d{{4}}-\d{{2}}-\d{{2}}\b|\b\d{{1,2}}/\d{{1,2}}/\d{{2,4}}\b",
    "number": r"(?<![\w.])[-+]?\d(?:[\d,.]|[   ](?=\d{3}\b))*\d(?:\s?(?:%|€|\$|k€|M€|ms|s|min|h|j|jours|days|km|kg|Go|GB|Mo|MB|x|×)(?![A-Za-zÀ-ÿ]))?|(?<![\w.])\d(?:\s?(?:%|€|\$|x|×)(?![A-Za-zÀ-ÿ]))?",
    "quote": r"«\s?[^»]{3,200}?\s?»|“[^”]{3,200}”|\"[^\"\n]{3,200}\"",
    "code": r"`[^`\n]+`",
    "acronym": r"\b[A-Z][A-Z0-9]{1,}(?:-[A-Z0-9]+)*\b",
    "name": r"(?<=[a-zà-ÿ,;:] )(?:[A-ZÀ-Ý][\w’'-]+)(?: (?:de |du |van |von )?[A-ZÀ-Ý][\w’'-]+){0,3}",
}
COMPILED = {k: re.compile(v, re.IGNORECASE if k == "date" else 0) for k, v in PATTERNS.items()}


def norm(kind: str, s: str) -> str:
    s = unicodedata.normalize("NFKC", s).strip()
    if kind == "number":
        s = re.sub(r"[   ]", "", s)
        s = s.replace(",", ".") if re.fullmatch(r"[-+]?\d+,\d+\D*", s) else s.replace(",", "")
        s = re.sub(r"(?<=\d)\.(?=\d{3}\b)", "", s) if s.count(".") > 1 else s
    if kind in ("quote",):
        s = re.sub(r"^[«“\"]\s?|\s?[»”\"]$", "", s)
    return s.lower()


def anchors(text: str) -> dict[str, set[str]]:
    found: dict[str, set[str]] = {k: set() for k in PATTERNS}
    taken: list[tuple[int, int]] = []
    for kind in ("url", "email", "code", "quote", "date", "number", "acronym", "name"):
        for m in COMPILED[kind].finditer(text):
            if any(a <= m.start() < b for a, b in taken) and kind not in ("quote",):
                continue
            val = m.group(0).strip(" ,.;:")
            if kind == "number" and re.fullmatch(r"\d", val):
                continue  # single digits are too noisy
            found[kind].add(norm(kind, val))
            if kind in ("url", "email", "code", "date"):
                taken.append((m.start(), m.end()))
    return found


def flat(text: str) -> str:
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", text)).lower()


def load(path: str) -> str:
    return "\n\n".join(b.text for b in extract(path, include_code=True) if b.kind != "frontmatter")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("original")
    ap.add_argument("rewrite")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    before, after = anchors(load(a.original)), anchors(load(a.rewrite))
    result = {"missing": {}, "added": {}}
    text_a, text_b = flat(load(a.original)), flat(load(a.rewrite))
    for kind in PATTERNS:
        if kind == "number":
            miss = sorted(before[kind] - after[kind])
            add = sorted(after[kind] - before[kind])
        else:  # a name or quote may survive in a different position or case
            miss = sorted(v for v in before[kind] if v not in text_b)
            add = sorted(v for v in after[kind] if v not in text_a)
        if miss:
            result["missing"][kind] = miss
        if add:
            result["added"][kind] = add
    if a.format == "json":
        json.dump(result, sys.stdout, ensure_ascii=False, indent=1)
        print()
    else:
        print(f"## Preservation check — {Path(a.original).name} → {Path(a.rewrite).name}\n")
        for title, key, note in (("Missing in rewrite (dropped?)", "missing", "Restore unless a pattern required the cut; say which."),
                                 ("Only in rewrite (invented?)", "added", "Each one must come from the source or the user. Otherwise remove it or mark [À PRÉCISER].")):
            print(f"### {title}")
            items = result[key]
            if not items:
                print("- none\n")
                continue
            for kind, vals in items.items():
                print(f"- {kind}: " + " · ".join(vals[:40]) + (" …" if len(vals) > 40 else ""))
            print(f"\n_{note}_\n")
        print("_Names and acronyms are heuristics: a reworded sentence can move a name without losing it. Check by reading._")
    if a.strict and (result["missing"] or result["added"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
