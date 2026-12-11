# Changelog — epure

Versions follow Semantic Versioning. The current version is also in `SKILL.md`
(`metadata.version`) and in the git tag `epure-<version>`.

## 1.2.0

- Original tone kept: register, person and form of address, sentence types,
  attitude and trade vocabulary stay as they were; `diff_spans.py` flags a new
  person or form of address and an added "!" or "?"; `slop_scan.py` flags mixed
  tu/vous.
- Shortest correction: delete before replacing, shorter word before recasting;
  a correction is never longer than the passage it fixes; no compensating
  intensifier.
- Gushing praise and verbiage handled as patterns (FR-C8, FR-D4, EN-C7, EN-C8).
- Contributions from devswha/patina (voice and register kept by default).

## 1.1.0

- Renamed from "humanizer" to epure.
- Surgical retouch by default: only the smallest passage carrying the tell is
  changed; `reformule` / `rewrite` and `restructure` on request only.
- New script `diff_spans.py`: flags a retouch above 15 % of words touched or a
  changed passage longer than 25 words.
- Patterns merged from avoid-ai-writing and avoid-ai-writing-fr.

## 1.0.0

- First version, named "humanizer": French and English text, documents
  (`.md`, `.docx`, `.pdf`) and UI review, with 7 scripts.
