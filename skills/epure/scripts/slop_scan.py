#!/usr/bin/env python3
"""Deterministic AI-slop scan for prose (English and French).

Reads .md, .txt, .docx, .pdf or .html, skips code blocks, inline code and
URLs, and reports:
  * pattern hits per paragraph (id + location, so a reviewer can point at it)
  * hotspots: paragraphs where three or more different tells co-occur
  * rhythm / typography statistics (sentence-length dispersion, dashes,
    bold, emojis, French spacing and quote consistency, ...)
  * a density index = weighted hits per 1,000 words

The index is a signal for a human or model reviewer, never a verdict on who
wrote the text. Formal French and careful English contain some of these
patterns legitimately; act on clusters, not single words.

For Markdown files, formatting tells (bold-label lists, emoji bullets,
stacked short paragraphs...) are listed but kept out of the index, because
they are the native format of technical documentation. Use --count-format
for prose meant for e-mail, Word, social posts or articles.

Usage:
    python3 slop_scan.py FILE [FILE...] [--lang auto|en|fr] [--format md|json]
                         [--count-format | --no-count-format]
                         [--fail-above N] [--max-findings N]
Exit code: 0, or 2 when --fail-above is set and a file's index exceeds it.
Ignore a line by adding the marker `slop-ignore` to it.
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from extract_text import Block, extract  # noqa: E402
from text_rules import RULES  # noqa: E402

FLAGS = re.IGNORECASE | re.MULTILINE
COMPILED = [(r, re.compile(r[4], FLAGS)) for r in RULES]

# Tells that are native in Markdown documentation (README, specs, templates):
# reported, but kept out of the index for .md/.mdx unless --count-format.
FORMAT_CATS = {"formatting"}
FORMAT_RULES = {"stat-oneliner-paras", "stat-bold", "stat-oversectioning", "fr-pourcent-colle", "any-unicode-ornament"}
MARKDOWN_EXT = {".md", ".mdx", ".markdown"}


def is_format(f: dict) -> bool:
    return f["category"] in FORMAT_CATS or f["rule"] in FORMAT_RULES


FR_STOP = set("le la les des est une et que qui dans pour pas sur du au aux ce cette sont avec plus nous vous il elle on mais ou être".split())
EN_STOP = set("the and is of to that with for not are this it be on as was by have from or at an you we they".split())

INLINE_CODE = re.compile(r"`[^`\n]+`")
URL = re.compile(r"https?://\S+|www\.\S+")
MD_LINK_TARGET = re.compile(r"\]\([^)]*\)")
SENT_SPLIT = re.compile(r"(?<=[.!?…])[\"»”)]?\s+(?=[«\"“(]?[A-ZÀ-ÖØ-Ý0-9])")
WORD = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9’'-]+")
EMOJI = re.compile(r"[\U0001F300-\U0001FAFF☀-➿⭐✅❌✔]")
SMALL_WORDS_EN = set("a an the and or but nor for so yet of in on at to by up as is it vs via with from into over per".split())
SMALL_WORDS_FR = set("le la les l un une des de du d et ou à au aux en par pour sur sous dans avec sans ni que qui ce cet cette se sa son ses".split())

HDR = {
    "fr": {
        "title": "Rapport anti-slop", "per": "1 000 mots", "lang": "Langue", "words": "Mots", "index": "Indice de densité",
        "level": {"low": "faible", "mid": "modéré", "high": "élevé"}, "hot": "Points chauds (≥ 3 signaux différents dans le même bloc)",
        "find": "Constats", "stats": "Rythme et typographie", "none": "Aucun motif détecté.",
        "cols": "| Bloc | Emplacement | Motif | Extrait | Piste | Réf. |",
        "caveat": "Signaux, pas un verdict sur l'auteur. Agir sur les grappes ; une occurrence isolée est souvent humaine.",
        "cats": "Catégories", "fmt": "Mise en forme Markdown (hors indice, --count-format pour l'inclure)", "more": "constats supplémentaires non affichés (--max-findings)",
    },
    "en": {
        "title": "Anti-slop report", "per": "1,000 words", "lang": "Language", "words": "Words", "index": "Density index",
        "level": {"low": "low", "mid": "moderate", "high": "high"}, "hot": "Hotspots (≥ 3 different tells in one block)",
        "find": "Findings", "stats": "Rhythm and typography", "none": "No pattern found.",
        "cols": "| Block | Location | Pattern | Excerpt | Fix | Ref |",
        "caveat": "Signals, not a verdict on authorship. Act on clusters; a single hit is often human.",
        "cats": "Categories", "fmt": "Markdown formatting (not in index, use --count-format)", "more": "more findings not shown (--max-findings)",
    },
}


def detect_lang(text: str) -> str:
    words = [w.lower() for w in WORD.findall(text[:20000])]
    fr = sum(w in FR_STOP for w in words)
    en = sum(w in EN_STOP for w in words)
    return "fr" if fr > en else "en"


def clean(text: str) -> str:
    text = "\n".join(line for line in text.splitlines() if "slop-ignore" not in line)
    text = MD_LINK_TARGET.sub("]", text)
    text = URL.sub(" ", text)
    return INLINE_CODE.sub(" ", text)


def sentences(text: str) -> list[str]:
    flat = re.sub(r"\s*\n\s*", " ", text)
    return [s.strip() for s in SENT_SPLIT.split(flat) if len(WORD.findall(s)) >= 2]


def is_title_case(heading: str, lang: str, vocab: set[str] | None = None) -> bool:
    """All content words capitalised, and at least two of them are ordinary
    words (seen lowercase in the body), so proper nouns do not count."""
    words = [w for w in re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ’'-]+", heading)]
    if len(words) < 3:
        return False
    small = SMALL_WORDS_FR if lang == "fr" else SMALL_WORDS_EN
    content = [w for w in words[1:] if w.lower() not in small and not w.isupper()]
    if len(content) < 2 or not all(w[0].isupper() for w in content):
        return False
    if vocab is None:
        return True
    common = [w for w in content if w.lower() in vocab]
    return len(common) >= 2


def scan_file(path: str, lang_opt: str, count_format: bool | None = None) -> dict:
    blocks = extract(path)
    prose = [b for b in blocks if b.kind in ("para", "list", "quote", "heading", "table")]
    full = "\n\n".join(clean(b.text) for b in prose)
    lang = detect_lang(full) if lang_opt == "auto" else lang_opt
    words_total = len(WORD.findall(full))
    if count_format is None:
        count_format = Path(path).suffix.lower() not in MARKDOWN_EXT
    body_vocab = {w.lower() for b in prose if b.kind != "heading" for w in WORD.findall(clean(b.text)) if w.islower()}

    findings = []
    per_block_rules: dict[str, set] = defaultdict(set)
    per_block_weight: Counter = Counter()

    def add(b: Block, rule_id, cat, weight, label, hint, ref, excerpt):
        findings.append({"block": b.id, "loc": b.loc, "rule": rule_id, "category": cat, "weight": weight,
                         "label": label, "hint": hint, "ref": ref, "excerpt": excerpt})
        per_block_rules[b.id].add(rule_id)
        per_block_weight[b.id] += weight

    for b in prose:
        t = clean(b.text)
        if not t.strip():
            continue
        for (rid, rlang, cat, weight, _rx, label, hint, ref), rx in COMPILED:
            if rlang not in (lang, "any"):
                continue
            for m in rx.finditer(t):
                s = max(0, m.start() - 25)
                e = min(len(t), m.end() + 25)
                excerpt = ("…" if s else "") + re.sub(r"\s+", " ", t[s:e]).strip() + ("…" if e < len(t) else "")
                add(b, rid, cat, weight, label, hint, ref, excerpt)
        if b.kind == "heading" and is_title_case(t, lang, body_vocab if len(body_vocab) > 50 else None):
            w = 2 if lang == "fr" else 1
            label = "Titre en Title Case (anglicisme)" if lang == "fr" else "Title Case heading"
            add(b, "any-title-case", "formatting", w, label,
                "Majuscule au premier mot seulement." if lang == "fr" else "Use sentence case.",
                "FR-F1" if lang == "fr" else "EN-D2", t[:80])

    # ------------------------------------------------------------ statistics
    body = [b for b in prose if b.kind in ("para", "list", "quote")]
    sents = [s for b in body for s in sentences(clean(b.text))]
    lens = [len(WORD.findall(s)) for s in sents]
    k = max(words_total, 1) / 1000
    stats: dict = {"sentences": len(lens)}
    signals = []  # (id, weight, label, hint, ref)
    if len(lens) >= 8:
        mean = statistics.mean(lens)
        sd = statistics.pstdev(lens)
        short = sum(n < 10 for n in lens) / len(lens)
        long_ = sum(n > 35 for n in lens) / len(lens)
        stats.update({"sent_mean": round(mean, 1), "sent_sd": round(sd, 1), "sent_cv": round(sd / mean, 2) if mean else 0,
                      "short_lt10": f"{short:.0%}", "long_gt35": f"{long_:.0%}"})
        if mean and sd / mean < 0.35 and len(lens) >= 12:
            signals.append(("stat-low-burstiness", 2,
                            "Longueurs de phrases trop régulières" if lang == "fr" else "Sentence lengths too uniform",
                            "Réintroduire des phrases courtes (<10 mots) et quelques longues (>35)." if lang == "fr" else "Add some short (<10 words) and some long sentences.",
                            "FR-G2" if lang == "fr" else "EN-B2"))
    # paragraph uniformity and one-line paragraphs (LinkedIn style)
    plens = [len(WORD.findall(clean(b.text))) for b in body if b.kind == "para"]
    if len(plens) >= 6:
        stats["para_sd_words"] = round(statistics.pstdev(plens), 1)
        oneliners = sum(n <= 14 for n in plens) / len(plens)
        stats["short_paras"] = f"{oneliners:.0%}"
        if oneliners > 0.5:
            signals.append(("stat-oneliner-paras", 2,
                            "Paragraphes d'une ligne empilés (style LinkedIn)" if lang == "fr" else "Stacked one-line paragraphs",
                            "Fusionner en vrais paragraphes." if lang == "fr" else "Merge into real paragraphs.",
                            "FR-G3" if lang == "fr" else "EN-A2"))
    dashes = len(re.findall(r"—|\s–\s|\s--\s", full))
    stats["dashes_per_1k"] = round(dashes / k, 1)
    if dashes >= 3 and dashes / k > 4:
        signals.append(("stat-dashes", 1, "Tirets cadratins en série" if lang == "fr" else "Dash overuse",
                        "Virgule, deux-points, parenthèses ou point." if lang == "fr" else "Use a comma, colon, parentheses or a period.",
                        "FR-F1" if lang == "fr" else "EN-B3"))
    raw_all = "\n".join(b.text for b in prose)
    bold = len(re.findall(r"\*\*[^*\n]+\*\*|__[^_\n]+__", raw_all))
    stats["bold_per_1k"] = round(bold / k, 1)
    if bold >= 4 and bold / k > 8:
        signals.append(("stat-bold", 1, "Gras mécanique" if lang == "fr" else "Mechanical bold",
                        "Garder le gras pour la navigation." if lang == "fr" else "Keep bold for navigation only.",
                        "FR-F2" if lang == "fr" else "EN-D1"))
    emojis = len(EMOJI.findall(raw_all))
    stats["emojis"] = emojis
    lists = sum(b.kind == "list" for b in body)
    stats["list_share"] = f"{lists / max(len(body), 1):.0%}"
    headings = sum(b.kind == "heading" for b in prose)
    stats["headings_per_1k"] = round(headings / k, 1)
    if headings >= 4 and headings / k > 12:
        signals.append(("stat-oversectioning", 1, "Sur-sectionnement (titre tous les 2 paragraphes)" if lang == "fr" else "Over-sectioning",
                        "Un titre doit couvrir 4–5 paragraphes." if lang == "fr" else "A heading should govern several paragraphs.",
                        "FR-G5" if lang == "fr" else "EN-D2"))
    triads = len(re.findall(r"\b[\w’'-]+(?: [\w’'-]+){0,2}, [\w’'-]+(?: [\w’'-]+){0,2},? (?:and|et|or|ou) [\w’'-]+", full))
    stats["triads_per_1k"] = round(triads / k, 1)
    if triads >= 3 and triads / k > 6:
        signals.append(("stat-triads", 1, "Énumérations par trois répétées" if lang == "fr" else "Repeated triads",
                        "Garder 3 items seulement quand le sens en compte 3." if lang == "fr" else "Keep three items only when there are three.",
                        "FR-G1" if lang == "fr" else "EN-B1"))
    # repeated sentence openers
    openers = [WORD.findall(s)[0].lower() for s in sents if WORD.findall(s)]
    runs = sum(1 for i in range(len(openers) - 2) if openers[i] == openers[i + 1] == openers[i + 2])
    stats["opener_runs"] = runs
    if runs:
        signals.append(("stat-openers", 1, "Phrases consécutives à attaque identique" if lang == "fr" else "Repeated sentence openings",
                        "Varier l'attaque ou fusionner." if lang == "fr" else "Vary or merge.", "FR-G2" if lang == "fr" else "EN-B2"))
    # quotes and apostrophes consistency
    styles = {"«»": raw_all.count("«"), "“”": raw_all.count("“"), '""': len(re.findall(r'(?<![=\w])"(?=\w)', raw_all))}
    used = [s for s, n in styles.items() if n]
    stats["quote_styles"] = ", ".join(f"{s}×{styles[s]}" for s in used) or "-"
    if len(used) >= 2:
        signals.append(("stat-quote-mix", 1,
                        "Guillemets mélangés" if lang == "fr" else "Mixed quotation marks",
                        "Un seul style dans tout le texte." if lang == "fr" else "Pick one style.", "FR-F1" if lang == "fr" else "EN-D3"))
    apos_curly, apos_straight = raw_all.count("’"), len(re.findall(r"\w'\w", raw_all))
    if apos_curly and apos_straight and min(apos_curly, apos_straight) >= 2:
        stats["apostrophes"] = f"’×{apos_curly} '×{apos_straight}"
        signals.append(("stat-apos-mix", 1, "Apostrophes droites et courbes mélangées" if lang == "fr" else "Mixed apostrophes",
                        "Uniformiser." if lang == "fr" else "Make consistent.", "FR-F1" if lang == "fr" else "EN-D3"))
    if lang == "fr":
        tight = len(re.findall(r"(?<=[A-Za-zÀ-ÿ»)\]])[;!?](?=\s|$)|(?<=[A-Za-zÀ-ÿ»)\]]):(?=\s)", full))
        stats["fr_no_space_before_punct"] = tight
        ega = len(re.findall(r"\bégalement\b", full, re.I))
        nota = len(re.findall(r"\bnotamment\b", full, re.I))
        stats["egalement_per_1k"] = round(ega / k, 1)
        stats["notamment_per_1k"] = round(nota / k, 1)
        if ega >= 3 and ega / k > 4:
            signals.append(("stat-egalement", 1, "« également » surreprésenté", "« aussi », ou rien ; un par paragraphe au plus.", "FR-D1"))
        if nota >= 3 and nota / k > 3:
            signals.append(("stat-notamment", 1, "« notamment » surreprésenté", "« en particulier », « entre autres », ou restructurer.", "FR-D1"))
        tu = len(re.findall(r"\b(?:tu|toi|ton|ta|tes|t[’'](?=[aeéèêiouhy]))\b", full, re.I))
        vous = len(re.findall(r"\b(?:vous|votre|vos)\b", full, re.I))
        if tu >= 2 and vous >= 2:
            stats["fr_tu_vous"] = f"tu×{tu} vous×{vous}"
            signals.append(("stat-tu-vous", 1, "Tutoiement et vouvoiement mélangés", "Garder la forme d'adresse dominante de l'auteur.", "FR-T1"))
        caps_colon = len(re.findall(r"(?<!\d)\s?:\s+(?:Le|La|Les|Il|Elle|Ils|Elles|Ce|Cette|Cela|Un|Une|Des|On|Nous|Vous)\s", full))
        if caps_colon >= 3:
            stats["fr_caps_after_colon"] = caps_colon
            signals.append(("stat-caps-colon", 1, "Majuscule après deux-points (usage anglais)", "Minuscule après « : » en français.", "FR-F1"))

    for sid, w, label, hint, ref in signals:
        findings.append({"block": "—", "loc": "document", "rule": sid, "category": "statistics", "weight": w,
                         "label": label, "hint": hint, "ref": ref, "excerpt": ""})

    counted = [f for f in findings if count_format or not is_format(f)]
    weight_sum = sum(f["weight"] for f in counted)
    index = round(weight_sum / max(words_total, 300) * 1000, 1)  # floor: one weak hit in a short text is not a trend
    level = "low" if index < 6 else ("mid" if index < 15 else "high")
    blk_rules: dict[str, set] = defaultdict(set)
    blk_weight: Counter = Counter()
    for f in counted:
        if f["block"] != "—":
            blk_rules[f["block"]].add(f["rule"])
            blk_weight[f["block"]] += f["weight"]
    hotspots = [bid for bid, rules in blk_rules.items() if len(rules) >= 3 or blk_weight[bid] >= 6]
    cats = Counter(f["category"] for f in counted)
    fmt = Counter(f["label"] for f in findings if is_format(f)) if not count_format else Counter()
    return {"file": path, "lang": lang, "words": words_total, "index": index, "level": level,
            "count_format": count_format, "format_not_counted": dict(fmt.most_common()),
            "hotspots": hotspots, "categories": dict(cats.most_common()), "stats": stats,
            "findings": counted, "blocks": {b.id: b.loc for b in prose}}


def render_md(rep: dict, max_findings: int) -> str:
    h = HDR[rep["lang"]]
    out = [f"## {h['title']} — `{Path(rep['file']).name}`", ""]
    out.append(f"- {h['lang']} : {rep['lang']} · {h['words']} : {rep['words']}")
    out.append(f"- {h['index']} : **{rep['index']}** / {h['per']} ({h['level'][rep['level']]})")
    if rep["categories"]:
        out.append(f"- {h['cats']} : " + ", ".join(f"{c} ×{n}" for c, n in rep["categories"].items()))
    if rep.get("format_not_counted"):
        out.append(f"- {h['fmt']} : " + ", ".join(f"{c} ×{n}" for c, n in rep["format_not_counted"].items()))
    out.append("")
    if rep["hotspots"]:
        out.append(f"### {h['hot']}")
        for bid in rep["hotspots"]:
            rules = sorted({f['label'] for f in rep['findings'] if f['block'] == bid})
            out.append(f"- **{bid}** ({rep['blocks'].get(bid, '')}) : " + " · ".join(rules))
        out.append("")
    out.append(f"### {h['find']}")
    if not rep["findings"]:
        out.append(h["none"])
    else:
        out.append(h["cols"])
        out.append("|---|---|---|---|---|---|")
        ordered = sorted(rep["findings"], key=lambda f: (-f["weight"], f["block"]))
        for f in ordered[:max_findings]:
            ex = f["excerpt"].replace("|", "\\|")[:110]
            out.append(f"| {f['block']} | {f['loc']} | {f['label']} ({f['weight']}) | {ex} | {f['hint']} | {f['ref']} |")
        if len(ordered) > max_findings:
            out.append(f"\n… {len(ordered) - max_findings} {h['more']}")
    out.append("")
    out.append(f"### {h['stats']}")
    out.append(", ".join(f"{k_}={v}" for k_, v in rep["stats"].items()))
    out.append("")
    out.append(f"_{h['caveat']}_")
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--lang", choices=["auto", "en", "fr"], default="auto")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--fail-above", type=float, default=None, help="exit 2 if a file's index exceeds this value")
    ap.add_argument("--max-findings", type=int, default=60)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--count-format", dest="count_format", action="store_true", default=None,
                   help="count Markdown formatting tells in the index (default for .docx/.pdf/.txt/.html)")
    g.add_argument("--no-count-format", dest="count_format", action="store_false",
                   help="report formatting tells separately (default for .md/.mdx)")
    a = ap.parse_args()
    reports = [scan_file(f, a.lang, a.count_format) for f in a.files]
    if a.format == "json":
        json.dump(reports if len(reports) > 1 else reports[0], sys.stdout, ensure_ascii=False, indent=1)
        print()
    else:
        print("\n\n".join(render_md(r, a.max_findings) for r in reports))
    if a.fail_above is not None and any(r["index"] > a.fail_above for r in reports):
        worst = max(reports, key=lambda r: r["index"])
        print(f"slop_scan: index {worst['index']} > {a.fail_above} in {worst['file']}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
