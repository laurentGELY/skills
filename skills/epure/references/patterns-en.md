# English patterns

Catalogue for English prose. Ordered strongest first inside each family.
Strength: **S** = act on one sighting · **M** = act when it repeats or sits
next to other tells · **W** = weak alone, only in clusters.

The ids (EN-A1 …) are the `ref` values printed by `scripts/slop_scan.py`.
Structure (families A, B, G) survives a word-level cleanup; vocabulary (C1)
changes with every model release. Spend effort in that order.

Sources: blader/humanizer v4 (main skeleton), avoid-ai-writing by Conor
Bronsdon (editing contract, family H), unslop (structure/epistemics, "clean
slop"), no-ai-slop (detect mode, portability test), slopbeth (evidence
boundary), stop-slop, Cursor unslop. Details in `sources.md`.

**How epure uses this catalogue: retouch, do not rewrite.** Fix each tell by
changing the smallest span that removes it (a word, a phrase, a clause),
leave neighbouring sentences byte-identical, add no fact. Family G is
**reported** to the author and edited only on an explicit request to
restructure. Examples below show the retouch, not a rewrite.

---

## Tone and concision (apply to every fix)

Keep the original tone: register, person and form of address (I, we, you),
questions and exclamations, the author's attitude, domain vocabulary. A
retouch never makes text more formal, casual, polite or enthusiastic. Pick
the shortest valid fix: delete before replacing, a shorter word before a
rephrase, never a fix longer than its span. `diff_spans.py` flags fixes that
lengthen the text or bring a new person, address form, "!" or "?".

## A. Staging instead of stating

**EN-A1 · Not X but Y (S).** "Not just X, but Y", "It's not X, it's Y",
"X rather than Y" used for weight, the split form ("This does not mean X.
It means Y."), negative listings ("Not a tool. Not a toy. A partner."), and
the clipped tail (", no guessing"). The negative half answers a claim nobody
made. State Y. Keep a contrast only when readers really believe X, or when
both halves carry information.
> It's not just about the beat; it's part of the aggression.
> → The heavy beat makes the song more aggressive.

**EN-A2 · One-line closers and dramatic fragments (S).** A one-sentence
paragraph restating the previous one ("That's the real win.", "That
distinction matters.", "Let that sink in."), a sentence naming what an
example just showed ("This shows the importance of…"), rows of fragments
("No prior. No nostalgia."), ALL-CAPS or dotted emphasis (every. single.
day.), a closing "Overall/Ultimately" that repeats the verdict, and stacked
one-line paragraphs. Cut the closer; merge fragments into one sentence with a
claim. A short sentence is fine when it adds a fact.

**EN-A3 · Sayings that sound deep (M).** "The real question is", "at its
core", "what really matters", "X is the language of Y", "X becomes a trap",
"not a tool but a mirror". Replace the aphorism with the plain claim.

**EN-A4 · Staged run-ups and faux insight (S).** "Let's dive in", "Here's the
thing", "Here's what you need to know", "Honestly?" as a standalone opener,
"In today's fast-paced world", "What nobody tells you", "The part everyone
misses", "What if I told you", "Plot twist:", colon reveals ("The best part:
it learns."), and "the part" used instead of naming the thing ("the hard part
is…"). Remove the run-up, then check the claim stands without it.

**EN-A5 · Arguing with no one (M).** "To be clear", "I'm not saying", "Don't
get me wrong", "A tempting approach would be…", "You might think… but". The
text rejects an objection or option that appears nowhere else. Remove it,
unless the objection is real, attributed and answered.

**EN-A6 · Interpretive metadiscourse (M).** "It's worth noting", "It's
important to remember", "As you can see", "The key takeaway is", "In this
article we will". The text tells the reader how to read instead of giving
them something to read. Delete and start with the fact.

## B. Rhythm by rule

**EN-B1 · Forced triads (M).** Three adjectives, three parallel clauses,
three examples, three facts then a lesson. Keep three only when there are
three. Two items often read more human than three.

**EN-B2 · Metronome rhythm (M).** Sentences of similar length (the scanner's
`sent_cv` below ~0.35), paragraphs of similar length, the same paragraph
shape every time (claim, two supports, mini-conclusion), consecutive
sentences opening with the same word. Vary length for real: a few sentences
under ten words, one or two long ones that take their time.

**EN-B3 · Dashes as universal connector (M; W alone).** Em/en dashes and
` -- ` doing the work of commas, colons and periods. Choose the real
relation: comma, colon, parentheses or two sentences. Match the writer's own
rate if a sample uses dashes. Never touch dashes in code, paths or URLs.

**EN-B4 · Stacked qualifiers (W).** "Could potentially", "might arguably",
"it could be argued that". One hedge, placed on the claim that is actually
uncertain. Uniform confidence is a tell too: real doubt is uneven.

**EN-B5 · False ranges (W).** "From the Big Bang to dark matter, from
startups to enterprises" where the poles are not on a scale. List what you
mean.

## C. Inflation and borrowed authority

The fact underneath is usually fine. Keep it, drop the dressing.

**EN-C1 · AI vocabulary (W, strong in clusters).** delve, tapestry,
testament, pivotal, crucial, underscore, showcase, vibrant, intricate,
interplay, meticulous, garner, bolster, foster, seamless, leverage, empower,
streamline, robust (figurative), landscape/ecosystem/realm (abstract),
transformative, elevate, unlock potential, navigate the complexities,
north star, flywheel; sentence-initial Additionally / Moreover /
Furthermore. Use the plain word. A formal word outside this list is not a
tell.

**EN-C2 · Inflated significance (M).** "Stands as a testament", "plays a
pivotal role", "marking a turning point", "reflects broader trends",
"setting the stage", "enduring legacy"; the stock "Despite these
challenges… continues to thrive" section; generic upbeat endings ("the future
looks bright", "exciting times ahead"); vague association ("is associated
with" when the relation is known). End on the last concrete fact.

**EN-C3 · Shallow -ing tails (M).** ", highlighting…", ", ensuring…",
", reflecting…", ", contributing to…". A participle bolted on to add meaning
nobody sourced. Cut it, or say what follows and who says so.

**EN-C4 · Sales language (M).** nestled, in the heart of, breathtaking,
renowned, rich heritage, boasts, world-class, state-of-the-art. Say what the
thing is, with a number if you have one.

**EN-C5 · Borrowed authority (M).** "Experts agree", "studies show",
"industry reports suggest", lists of outlets that "featured" someone. Name
the source and what it said, or cut. A missing citation alone is not a tell.

**EN-C7 · Hype and dithyramb (W, M stacked).** "absolutely incredible",
"mind-blowing", "game-changing", "thrilled and humbled to announce",
"beyond excited", "truly remarkable", "unprecedented", "don't sleep on
this". Delete the intensifier; do not swap in another. Keep enthusiasm the
author ties to a fact.

**EN-C8 · Verbose filler (W).** in order to → to · due to the fact that →
because · at this point in time → now · has the ability to → can · in the
event that → if · with regard to → about · it should be noted that → (cut) ·
make a decision → decide · conduct an analysis → analyse · in a timely
manner → (a date, or cut). Zombie nouns ("the implementation of the
securing of deliverables") get their verb back ("secure deliverables").

**EN-C6 · Copula avoidance (M).** "serves as", "stands as", "functions as",
"boasts", "features". Use *is* and *has*.

## D. Formatting by rule

**EN-D1 · Bold as decoration (M).** Bold on every key term; vertical lists
where every item starts with a bold label and a colon. Remove the bold;
turn the list into prose when the labels carry nothing.

**EN-D2 · Decorative structure (M).** Title Case Headings, emojis on headings
and bullets (🚀 💡 ✅ 1️⃣), arrows (→) as bullets, a horizontal rule between
every section, a heading every two paragraphs, an H1 that repeats the title,
headings written for effect instead of naming the content. Sentence case,
fewer headings, no ornaments.

**EN-D3 · Quotes and apostrophes (W).** Curly and straight marks mixed in one
text. Pick the style of the target format and hold it.

## E. Leftovers

**EN-E1 · Chatbot residue (S).** "Great question!", "Certainly!", "I hope
this helps", "Let me know if you'd like…", "Here is an overview…", pasted
artifacts (`oaicite`, `contentReference`, `turn0search0`,
`utm_source=chatgpt.com`, `[Your Name]`). Delete the wrapper, keep the
content. Plain "let me know" in a real message predates chatbots.

**EN-E2 · Knowledge-limit disclaimers and guesses (S).** "As of my last
update", "while specific details are limited", "not publicly available,
suggesting…", "likely grew up…". Say what the source does not show, or cut.
Never fill the gap with a plausible guess.

**EN-E3 · Writing about the document (M).** "This section explores", "the
table below compares", "compiled from public sources, anything unconfirmed
is flagged", "this function was added to replace…". Describe the subject,
not the document or how it was made. Keep a caveat that changes what the
reader should do.

## F. Wrong reader

**EN-F1 · Re-explaining what the reader knows (M, replies only).** A reply in
a thread that restates the problem, walks through the diagnosis and the
evidence, and reaches the decision in the last line. Lead with the decision;
keep the one fact the reader lacks. Act only when you can see the
conversation or the text is clearly a reply.

## G. Structure and epistemics (second order)

These survive a word-level cleanup, and they are what most readers actually
notice. In epure they go to the **Structure** section of the report, for the
author to decide; they are not retouched unless the user asks for
restructuring.

**EN-G1 · Chewed conclusions (M).** Every story ends with its lesson, every
paragraph with its meaning, every section with a recap. Trust the reader.

**EN-G2 · Catalogue without an angle (M).** Sections that could be reordered
without loss; every aspect covered at equal depth (definition, pros, cons,
best practices). Choose a point; make later sections depend on earlier ones.

**EN-G3 · Constant altitude (M).** No name, date, price, error message or
quote anywhere; 1,500 words of mid-level abstraction. Add one verifiable
detail per section, from the source or the user. Portability test: if a
sentence could move unchanged to another company's document, it says
nothing.

**EN-G4 · No holes (W).** Every question raised is answered; nothing is left
open; the writer never says "I don't know" or "we haven't tested X". Name
the real limit.

**EN-G5 · The list as avoidance (M).** A bullet list exactly where a decision
or trade-off should be. Replace it with a sentence that chooses.

**EN-G6 · Clean slop (M).** What a first cleanup produces: an aphoristic
closer on every paragraph, clipped fragment pairs, "That's not X. That's Y.",
balanced antitheses, "Here's what that means in practice". Budget one
punchline per text. Leave one or two sentences at half pressure ("We'll
see.").

**EN-G7 · Emotion as body metaphor (W, narrative).** "A tightening in her
chest", "the team felt the blow". People more often state the event and its
cost: "two of the five resigned that week".

---

## H. More patterns (from avoid-ai-writing)

**EN-H1 · Reasoning-chain artifacts (M).** "Let's think step by step", "Let
me break this down". Delete; the conclusion comes first.

**EN-H2 · False concession (M).** "While it has limitations, it remains
remarkable". The concession is raised only to be cancelled. Keep a named
limitation; drop the verdict that erases it.

**EN-H3 · Speculative scenario openers (M).** "Imagine a world where…",
"Picture this:". Start with the actual situation.

**EN-H4 · Contrast against the crowd (M).** "Most people think X. They're
wrong." State the claim and its evidence.

**EN-H5 · Numbered-list inflation (M).** "7 reasons why…", "Here are 5 tips".
Keep the real items.

**EN-H6 · Hashtag stuffing (S in social posts).** Four or more generic tags.
Keep one or two targeted ones.

**From patina's viral-hook pack (social posts):** shock numbers as the
hook, a mystery close ("the last one will surprise you"), statistics with no
source, a promise to the reader's future self, stacked short sentences
built for breath, a standalone aphoristic punchline. Report them; retouch
only the formula, never the claim.

**Also in avoid-ai-writing, weak alone:** "real/actual" inflation ("the real
impact"), self-labelled significance ("This is important:"), "less like X,
more like Y" reframes, future-narrative closers ("could become one of the
defining…"), false agency (an inanimate subject doing a human verb: "the
data decided"), trade-off-free promises, stacked rhetorical questions,
negation chains, a colon leading into a triad.

## When not to act

- Inside quotations, titles, proper names, or text that discusses a phrase.
- Informal human text (chat, comments, rants): lowercase, fragments and
  "lmk" are the register. One tell is not enough; chatbot residue excepted.
- Text written before November 30, 2022 is not AI-written.
- Reference, legal and technical prose stays neutral; do not add jokes or
  opinions to "add voice".
- A watched phrase the writer clearly chose, and can defend, stays.

## What carries a human voice: keep it, never add it

A specific odd detail; mixed feelings left unresolved; a dated reference; a
first-person choice the writer can explain; a real aside or
self-correction; uneven confidence with hedges on the soft spots. A retouch
leaves these alone. epure never adds opinions, anecdotes, jokes, fake typos
or hesitations the writer did not write.
