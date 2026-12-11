# UI review mode

Use for a screenshot, a live page, UI source (HTML, CSS, JSX/TSX, Vue,
Svelte, Tailwind), an artifact built in this session, or a design export.
The goal is the same as for text: find the choices nobody made on purpose,
and replace them with decisions that fit this product.

**The brief wins.** A gradient the brand asked for is not slop. Judge every
finding against the product, the audience and any `DESIGN.md` / brand guide.

## What each input allows

| Input | How to look | Limits |
|---|---|---|
| Screenshot | Read it visually, region by region | Contrast and spacing are estimates |
| Live URL | Open it in the session's browser, screenshot at ~1440 px and 375 px wide, run `scripts/ui_probe.js` with the browser's JavaScript tool | Needs a browser tool and site access |
| Source code | `python3 scripts/ui_scan.py <dir or files>` then read the flagged lines | No rendering: confirm visually when possible |
| Artifact from this session | Screenshot it (artifact emulator skill if available) | — |
| Figma / design file | Connected app if present, otherwise ask for a PNG export | — |

Optional deeper engine when Node and network are available:
`npx impeccable detect <dir|url>` (Impeccable, Apache-2.0, 62 deterministic
rules including rendered-page checks). Its installer offers telemetry: say so
to the user before installing.

## Procedure

0. **Context.** What is this screen's one job, for whom, on which platform?
   Is there a brand or design system? Ask only if the answer changes the
   review and cannot be inferred.
1. **Static scan** (source available): `ui_scan.py`. Rendered page:
   `ui_probe.js` gives contrast failures, font sizes, off-grid spacing,
   radii, gradients, glows, blur and animation counts.
2. **Craft pass**: the 12 concepts below, on desktop and mobile.
3. **Fingerprint pass**: the slop catalogue (UI-S1 to UI-S5).
4. **Copy pass**: every visible string through the text patterns
   (`patterns-en.md` / `patterns-fr.md`) plus the UI copy rules (UI-C).
5. **States pass**: empty, loading, error, success, disabled, focus, hover,
   pressed. Generated UIs routinely ship only the "full" state.
6. **Report** (format below). Fix it yourself only if the user asked for
   fixes.

## The 12 craft concepts (UI-K1 … UI-K12)

The lesson from Vineer Pasam's collection (see `sources.md`): an adjective
("make it cleaner") gets the model's average; a named concept with a
constraint gets a decision. Each fix below is written to be pasted as an
instruction.

| # | Concept | Default AI behaviour | Check | Fix instruction |
|---|---|---|---|---|
| UI-K1 | Visual hierarchy | Every element at the same weight | Squint: what do you see first, second, third? | One headline, one primary action per screen; everything else visibly quieter |
| UI-K2 | Whitespace | Every gap filled, sections pressed together | Space between groups larger than space inside them? | Double the space between sections; use space, not boxes, to group |
| UI-K3 | 8-point grid | 13 / 17 / 22 px picked one at a time | `spacing_off_4px_grid`, probe `spacingOffGrid` | Every margin, padding and gap a multiple of 8 (4 for dense UI) |
| UI-K4 | Type scale | A new size whenever one is needed | Count of distinct font sizes | One scale (ratio 1.2–1.333), five or six sizes, two weights |
| UI-K5 | One accent colour | Colour everywhere, purple gradients | Count of saturated colours | Neutral palette plus one accent, reserved for primary actions and state |
| UI-K6 | Contrast ratio | Elegant pale grey text | Probe `contrastFailures` | Body text ≥ 4.5:1, large text and UI parts ≥ 3:1 (WCAG AA) |
| UI-K7 | Optical alignment | Centred by bounding box | Play icons, arrows, text next to icons, numbers in columns | Align by eye: nudge triangles, align baselines, tabular numerals |
| UI-K8 | Empty state | Designed only with data | Screen with zero items | Say what goes here, plus one action to start |
| UI-K9 | Skeleton screen | Spinner on a blank page | Loads over ~300 ms | Skeleton shaped like the real content |
| UI-K10 | Micro-interaction | Everything animates, bounces | Which motion answers a user action? | One subtle response per action, 150–200 ms ease-out; respect reduced motion |
| UI-K11 | Affordance | Flat text nobody knows is clickable | Can you tell what is interactive without hovering? | Buttons look pressable (filled or outlined, hover, pressed and focus states); links distinct |
| UI-K12 | Restraint | Every effect at once | Count effects per component | Remove one effect from every component; spend boldness in one place |

## Slop fingerprints

Severity in the report: **strong** fingerprints above the fold are P1.

**UI-S1 Colour and surface.** Purple/violet/indigo gradients (the 2024–2025
signature); gradient text on headings or metrics; cyan or acid accents on
near-black; coloured glows and radial halos; glassmorphism on every panel;
decorative grid or dot backgrounds; the "tasteful" default of a warm cream
page (≈ #F4F1EA) with a high-contrast serif and a terracotta accent
(≈ #D97757).

**UI-S2 Typography.** Inter / Roboto / Geist / Poppins by reflex; one word of
the headline in italic, bold or colour; a tracked uppercase eyebrow label
above every heading; extreme negative tracking; a full-sentence H1 at display
size; flat hierarchy (sizes less than 1.25× apart).

**UI-S3 Layout and components.** Centred hero with headline, subline, two
buttons and invented stats; three equal feature cards each with an icon tile;
cards inside cards; one border radius on everything; hairline border plus wide
soft shadow on every card; 01 / 02 / 03 markers on content that is not a
sequence; emojis as icons; an arrow appended to every CTA; meta strings joined
with middle dots; a "trusted by" logo strip with no real customers.

**UI-S4 Motion.** Fade-and-slide on every section; lift on every card hover;
bounce or elastic easing; pulsing "live" dots on static data; marquees; a
typing cursor in the hero.

**UI-S5 Imagery.** Floating product mock on a gradient; 3D blobs and mesh
gradients; generated people; clip art assembled from primitive shapes.

**UI-C Copy.** UI-C1 generic CTA ("Get started", "En savoir plus", "Valider") →
name the action and its result ("Créer le projet", "Save changes"), and keep
the same verb through the flow ("Publier" → toast « Publié »). UI-C2 hero
clichés ("Unlock your potential", « Libérez votre potentiel ») → what it does,
for whom, with one fact. UI-C3 generic social proof ("Trusted by 10,000+") →
real and sourced, or removed. UI-C4 placeholders (Lorem ipsum, John Doe, Acme,
Jean Dupont) → real content or an explicit `[À FOURNIR]`. UI-C5 errors that
apologise or stay vague ("Oops! Something went wrong") → what happened and how
to fix it, in the interface's voice. Also: Title Case labels, exclamation
marks in system messages, « tu » and « vous » mixed, anglicisms
(« Impactez », « Boostez »).

## Report format

One sentence of overall verdict, then:

| Priority | Where | Finding | Concept / pattern | Fix |
|---|---|---|---|---|
| P0 | Pricing · body text | Grey #9CA3AF on white, 2.5:1 | UI-K6 contrast | Text ≥ 4.5:1: use the neutral-700 step |
| P1 | Hero | Purple→blue gradient + gradient H1 | UI-S1 | Solid neutral surface; accent only on the primary button |

- **P0** blocks use or accessibility (contrast failure on body text, no
  visible focus, no affordance on a primary action).
- **P1** strong fingerprint visible on first screen, or a missing core state
  (empty, error).
- **P2** notable pattern; **P3** polish.

Then a **Fix prompts** block: the instructions from the table, copy-pastable
for the next generation pass, using the concept vocabulary. Optional
scorecard: each of the 12 concepts rated 0 (missing), 1 (partial), 2 (done).

## Legitimate uses (do not flag)

Gradients and serifs the brand chose; monospace in developer tools; cards in
dashboards that hold real, comparable units; dense 4 px spacing in data
tables; motion that confirms a user action; numbered steps in a real process.
