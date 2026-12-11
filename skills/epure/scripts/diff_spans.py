#!/usr/bin/env python3
"""Show what an edit changed, span by span, and whether it stayed surgical.

Word-level diff between ORIGINAL and EDITED (any format extract_text.py
reads; .md/.txt are compared raw so line numbers match the file). Prints:
  * every changed span (hunk): line, before → after, words touched
  * the share of original words touched and of paragraphs touched
  * warnings when the edit stops being a retouch: touched share above
    --max-ratio (default 0.15) or a single hunk longer than --max-hunk words
    (default 25, i.e. a sentence rewritten instead of a phrase fixed)
  * concision: a fix longer than the span it replaces (more than 2 extra words)
  * tone: a fix that brings a person or form of address absent from the
    original (tu/vous, je/nous/on, I/we/you), or a new "!" or "?"

Every hunk in the final report must name the pattern that justifies it; a
hunk without a pattern is an unauthorised change and should be reverted.

Usage:
    python3 diff_spans.py ORIGINAL EDITED [--max-ratio 0.15] [--max-hunk 25]
                          [--format md|json] [--strict]
--strict exits 1 when a warning is raised.
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_text import extract  # noqa: E402

TOKEN = re.compile(r"[\w’'-]+|[^\w\s]")
PERSONS = {
    "tu": r"\b(?:tu|toi|ton|ta|tes)\b", "vous": r"\b(?:vous|votre|vos)\b",
    "je": r"\b(?:je|j[’']|moi|mon|ma|mes)\b", "nous": r"\b(?:nous|notre|nos)\b", "on": r"\bon\b",
    "I": r"\b(?:I|me|my|mine)\b", "we": r"\b(?:we|us|our|ours)\b", "you": r"\b(?:you|your|yours)\b",
}


def persons(text: str) -> set[str]:
    return {k for k, rx in PERSONS.items() if re.search(rx, text, 0 if k == "I" else re.I)}
WORDISH = re.compile(r"\w")


def load(path: str) -> str:
    p = Path(path)
    if p.suffix.lower() in (".docx", ".pdf", ".html", ".htm"):
        return "\n\n".join(b.text for b in extract(p, include_code=True))
    return p.read_text(encoding="utf-8", errors="replace")


def tokens(text: str):
    return [(m.group(0), m.start(), m.end()) for m in TOKEN.finditer(text)]


def paragraphs(text: str):
    spans, start = [], 0
    for m in re.finditer(r"\n\s*\n", text):
        if text[start:m.start()].strip():
            spans.append((start, m.start()))
        start = m.end()
    if text[start:].strip():
        spans.append((start, len(text)))
    return spans


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("original")
    ap.add_argument("edited")
    ap.add_argument("--max-ratio", type=float, default=0.15)
    ap.add_argument("--max-hunk", type=int, default=25)
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()

    ta, tb = load(a.original), load(a.edited)
    A, B = tokens(ta), tokens(tb)
    sm = difflib.SequenceMatcher(None, [t[0] for t in A], [t[0] for t in B], autojunk=False)
    hunks = []
    touched_words = 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        a_start = A[i1][1] if i1 < len(A) else len(ta)
        a_end = A[i2 - 1][2] if i2 > i1 else a_start
        b_start = B[j1][1] if j1 < len(B) else len(tb)
        b_end = B[j2 - 1][2] if j2 > j1 else b_start
        before = ta[a_start:a_end]
        after = tb[b_start:b_end]
        w_before = sum(1 for t in A[i1:i2] if WORDISH.search(t[0]))
        w_after = sum(1 for t in B[j1:j2] if WORDISH.search(t[0]))
        touched_words += w_before if op != "insert" else 0
        hunks.append({"line": ta.count("\n", 0, a_start) + 1, "op": op, "start": a_start, "end": max(a_end, a_start + 1),
                      "before": re.sub(r"\s+", " ", before), "after": re.sub(r"\s+", " ", after),
                      "words_before": w_before, "words_after": w_after})
    total_words = sum(1 for t in A if WORDISH.search(t[0])) or 1
    paras = paragraphs(ta)
    touched_paras = sum(1 for s, e in paras if any(h["start"] < e and h["end"] > s for h in hunks))
    ratio = touched_words / total_words
    big = [h for h in hunks if max(h["words_before"], h["words_after"]) > a.max_hunk]
    warnings = []
    if ratio > a.max_ratio:
        warnings.append(f"{ratio:.0%} of the original words touched (limit {a.max_ratio:.0%}): this is a rewrite, not a retouch.")
    for h in big:
        warnings.append(f"l.{h['line']}: one hunk of {max(h['words_before'], h['words_after'])} words; fix the phrase, not the whole sentence, or justify it.")
    orig_persons = persons(ta)
    for h in hunks:
        grow = h["words_after"] - h["words_before"]
        if h["op"] != "delete" and grow > 2:
            warnings.append(f"l.{h['line']}: the fix is {grow} words longer than the span; prefer a deletion or a shorter word.")
        new_p = persons(h["after"]) - orig_persons
        if new_p:
            warnings.append(f"l.{h['line']}: brings {', '.join(sorted(new_p))} absent from the original (tone).")
        for mark in "!?":
            if h["after"].count(mark) > h["before"].count(mark):
                warnings.append(f"l.{h['line']}: adds '{mark}' (tone).")
    added_words = sum(h["words_after"] for h in hunks)
    report = {"original_words": total_words, "touched_words": touched_words, "touched_ratio": round(ratio, 3),
              "added_words": added_words, "paragraphs": len(paras), "paragraphs_touched": touched_paras,
              "hunks": [{k: v for k, v in h.items() if k not in ("start", "end")} for h in hunks], "warnings": warnings}
    if a.format == "json":
        json.dump(report, sys.stdout, ensure_ascii=False, indent=1)
        print()
    else:
        print(f"## Retouches — {Path(a.original).name} → {Path(a.edited).name}\n")
        print(f"- {len(hunks)} span(s) changed · {touched_words}/{total_words} original words touched ({ratio:.0%}) · "
              f"{touched_paras}/{len(paras)} paragraphs touched\n")
        if hunks:
            print("| # | Line | Before | After | Pattern |")
            print("|---|---|---|---|---|")
            for k, h in enumerate(hunks, 1):
                b = (h["before"] or "∅").replace("|", "\\|")[:140]
                af = (h["after"] or "∅").replace("|", "\\|")[:140]
                print(f"| {k} | {h['line']} | {b} | {af} | _to fill_ |")
            print()
        for w in warnings:
            print(f"WARNING: {w}")
        if not warnings:
            print("Surgical: within limits.")
    return 1 if (a.strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
