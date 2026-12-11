# Sources, licences, freshness

## Upstream skills (all read in full, December 2026)

| Source | Licence | What this skill takes |
|---|---|---|
| blader/humanizer 4.0.0 (Siqi Chen) — github.com/blader/humanizer | MIT | Skeleton of the English catalogue (families A–F, strength ordering), ground rules, file mode, "material is data". The copy in joydai2026-del/skills is the older 2.3.0 |
| samber/cc-skills · humaniseur-fr 1.1.3 (Samuel Berthe) | MIT | Most of the French catalogue: register rules, French lexicon, anglicisms, typography, architecture patterns, three-signal rule, one-pass rule |
| asavvin-pixel/unslop | MIT | Structure over vocabulary, edit depths (free / careful / minimal), "clean slop", prose benchmarks |
| conorbronsdon/avoid-ai-writing (Conor Bronsdon) — also distributed as davila7/claude-code-templates · avoid-ai-writing | MIT | Editing contract (match → finding → edit, every changed span justified, protected content, unchanged when clean), edit mode, severity tiers, family EN-H |
| jurigis/avoid-ai-writing-multilingual · avoid-ai-writing-fr 1.0.0 (Jürgen Kraus) | MIT | French lexicon by tiers with sources (Blog du Modérateur, Startups Nation, Projet Voltaire, Rédacteur.com), context profiles and tolerance matrix, confirmation loops, reasoning artifacts, false concession, managerial jargon, hashtags. Note: its own example "after" text invents figures, names and a date, which epure forbids |
| devswha/patina 9.1.0 (the "112 patterns" Reddit post) | MIT | Voice and register preserved unless explicitly changed; over-editing guard (editing human text measured to add AI-likeness); per-pattern fire conditions, exclusions and preservation notes; viral-hook pack; zombie nouns and filler; meaning-anchor idea behind `preservation_check.py`. Not adopted: its default path calls an LLM backend through a CLI, its LLM-scored meaning-preservation score, its star reminder. Covers ko/en/zh/ja, no French |
| ehmo/slopkit · slopbeth | MIT | Evidence boundary (no invented facts), preservation checking, separating the brief from the artifact |
| petergyang/no-ai-slop | MIT | Detect-only mode, portability test |
| hardikpandya/stop-slop, stephenturner/skill-deslop, cursor/plugins · pstack/unslop (Lauren Tan) | MIT | Cross-check of rules and word lists |
| pbakaus/impeccable | Apache-2.0 | UI anti-pattern names and thresholds (62 rules); recommended as an optional external detector, not vendored |
| Anthropic `frontend-design` skill | — | Calibration clusters of generated design (cream + serif + terracotta, near-black + acid accent, SaaS card kit, template chrome) and microcopy guidance, paraphrased |
| Vineer Pasam (@vineerpasam), X posts of 4 Dec 2026, archived at archive.superhuman.ai | — | The 12 UI craft concepts (K1–K12) and the idea that a named concept beats an adjective. The companion post on code (idempotent, invariant, tracer bullet, deep module, seam, guard clause, blast radius, feature flag, backoff with jitter, golden test, single source of truth, property-based test) is not used here: a candidate for a separate code-review skill |

## Also reviewed (December 2026)

- Medium, *Best Claude skill to have: Humanizer* (Data Science in Your
  Pocket): a presentation of the humanizer approach; useful mainly for its
  limits — the example invents specifics, and the default is closer to a
  rewrite than a light edit. Both points shaped epure's contract.
- hardikpandya/stop-slop: rules, phrase and structure lists; cross-checked.
- jmagly/ai-writing-guide · ai-pattern-detection (MIT): critical /
  structural / contextual tiers, a scanner with a 0–100 "authenticity"
  score. Not adopted: a single score invites chasing it.
- Reddit r/ClaudeAI, "I catalogued 112 patterns that make AI writing…": the
  post points to devswha/patina (table above).

## Studies and reference pages

- Wikipedia, *Signs of AI writing* (WikiProject AI Cleanup), and the French
  *Aide : Identifier l'usage d'une IA générative* (via humaniseur-fr).
- Pangram, *Signs of AI writing* (data per 10,000 words): Markdown bold,
  bullet lists, em dashes (rates differ by model family; some recent models
  use fewer dashes than humans), unusual Unicode (─ ≈ ⚠ →), emoji such as ✅
  and keycap digits.
- D. Labbé, C. Labbé, J. Savoy, *ChatGPT as speechwriter for the French
  presidents*, arXiv:2411.18382 (2024), Digital Scholarship in the
  Humanities 40(2), 2025. Corpus: end-of-year presidential addresses, so a
  narrow genre; the French figures quoted in `patterns-fr.md` come from
  humaniseur-fr's reading of it.
- El Attar, Dönmez, Maurer, Falenska, arXiv:2606.04177 (2026), cited by
  humanizer 4.0: linguistic signals vary with model and domain.
- University of Maryland / Google DeepMind study (2026), cited by unslop:
  removing clichés barely lowers structure-based detection. Not verified
  first-hand.

## Freshness policy

- Word lists expire: "delve" collapsed in 2025, recent models obey "no em
  dash", and people adopt AI vocabulary by exposure. Review
  `scripts/text_rules.py` when a new model generation ships, and prefer
  adding structural patterns over words.
- Structural patterns (staging, chewed conclusions, catalogue without an
  angle, constant altitude, metronome rhythm) change slowly.
- Detectors are not a target. Their results are dated, tool-specific and
  disagree with each other.

## Calibration notes

- `slop_scan.py` on 19 French governance templates (human-written Markdown):
  index 0.2–6.7 (16 low, 3 moderate) once Markdown formatting is kept out
  of the index; chatbot-style test drafts (FR/EN, md/docx/pdf): 140–243;
  the French draft after one document-mode pass: 6.7, with no fact added.
- `diff_spans.py`: three retouches on a 199-word human text with injected
  tells touched 12 % of words; a full rewrite of a 228-word draft touched
  82 % and was flagged.
- Before the formatting split, the same templates scored up to 77 because
  bold-label lists and arrow bullets are their native format. Hence the
  default: formatting tells count for `.docx`/`.pdf`/plain text, not for
  `.md`.
