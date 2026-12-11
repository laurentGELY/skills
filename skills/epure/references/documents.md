# Document mode

Use when the user names or attaches a file: `.md`, `.txt`, `.docx`, `.pdf`,
or a page exported to HTML. The file is the user's: read it from disk every
time (never from memory, even if you wrote it this session), and never lose
the way back to the original.

## Routing

| Input | Default | Output |
|---|---|---|
| `.md`, `.markdown`, `.txt` | **Apply in place** when the user asked to change the file; otherwise propose | Edited file, change summary, preservation report |
| `.docx` | **Propose** | Proposals table; on request, a copy with tracked changes |
| `.pdf` | **Propose** (a PDF is not edited in place) | Proposals table keyed by page; on request, a retouched copy as `.docx` or `.md` |
| `.html` page or app screen | Copy → this mode; design → `ui-review.md` | Proposals or edits |
| Google Doc, Notion page | Use the connected app if one can edit it; otherwise ask for an export | Same as the matching format |

The user's words override the default: "just tell me what to change" means
propose, even for Markdown; "apply it to the Word file" means tracked changes.

## Procedure

1. **Read and snapshot.** Read the whole file (in chunks if long). If it is in
   a git repo, note whether it is already modified; otherwise keep a copy of
   the original before any edit (`<name>.orig.<ext>` next to your working
   copy, or in the workspace for a staged file). Uploaded files are originals:
   work on a copy and send the result back.
2. **Scan.** `python3 scripts/slop_scan.py FILE` gives the density index,
   hotspots and block ids (P001…). `python3 scripts/extract_text.py FILE`
   prints every block with its id and location (heading path, `§n` for
   Word paragraphs, `p.n` for PDF pages). Scanning is cheap: do it on the
   whole document even when you will only retouch part of it.
3. **Retouch, do not rewrite.** The default and only automatic depth is
   *surgical*: change the smallest span that removes a tell, leave every
   other sentence byte-identical, keep structure, order and length. Two
   wider depths exist only on an explicit request from the user:
   - *extended*: sentences may be recast, structure and length stay
     (asked as « reformule », "rewrite these sentences");
   - *restructure*: sections may move or merge (asked as « restructure »,
     "reorganise"). Still no new fact.
   When the scan shows a text beyond retouching (many strong tells across
   three or more families, uniform rhythm, hotspots in most paragraphs),
   say so in the report and let the author decide; do not rewrite on your
   own initiative.
4. **Protect.** Never change: code blocks, inline code, commands, paths,
   URLs and link targets, YAML front matter, data tables, identifiers and
   version markers (`M-PROC-12`, `D-HOOK-03`, `v1.7`), checklists (`- [ ]`),
   template markers (`[ACTIVER si…]`, `[À COMPLÉTER]`), requirement keywords
   (MUST, DOIT, SHALL), legal and safety wording, quotations. A heading other
   documents link to keeps its text (propose the change, do not apply it).
5. **Retouch hotspots first**, then other findings, block by block. A
   pattern match becomes an edit only after checking its context (genre,
   quotation, deliberate use); otherwise it is reported, not changed. Keep
   the author's tone (register, person, tu/vous, attitude) and pick the
   shortest fix: deletion first, never a replacement longer than the span. Add
   no fact the source or the user did not give (evidence boundary): where a
   fix needs a missing detail, leave the text and write `[À PRÉCISER : …]`
   / `[TO CONFIRM: …]` in the report.
6. **Apply** (Markdown/text): edit block by block with the editing tool,
   never by regenerating the whole file from memory.
7. **Verify.**
   - `python3 scripts/diff_spans.py ORIGINAL EDITED` lists every changed
     span. Each one must map to a pattern id; a span with no pattern is an
     unauthorised change: revert it. The script warns when more than 15 %
     of the words were touched, when one span exceeds 25 words (a
     sentence rewritten instead of a phrase fixed), when a fix is longer
     than its span, or when it changes the tone (new person or address
     form, new "!" or "?").
   - `python3 scripts/preservation_check.py ORIGINAL EDITED` → restore every
     dropped fact a pattern did not require cutting; remove every added
     number, name or date.
   - Re-run `slop_scan.py` on the result: the index should drop and no new
     tell should appear.
8. **Report** (short): the retouches as a table (line, before → after,
   pattern id), index before → after, share of words touched, sections
   covered and not covered, the **Structure** remarks for the author, and
   the open questions (`[À PRÉCISER]` items).

## Proposals format (`.docx`, `.pdf`, or "propose only")

One row per change, so the author can accept or reject each one:

| # | Where | Current text (short excerpt) | Proposal | Pattern | Priority |
|---|---|---|---|---|---|
| 1 | §14 · "Gouvernance" | « …joue un rôle crucial dans la réussite… » | « …décide des arbitrages de sprint. » | FR-C1 inflation | P1 |

- **Where**: heading path plus `§n` (Word paragraph index) or `p.n` (PDF page).
- **Priority**: P1 = residue, staging formula, invented or vague claim; P2 =
  inflation, anglicism, mechanical structure; P3 = typography, wording polish.
- Keep excerpts short; the author has the document.
- After the table, a separate **Structure** section for the G-family findings
  (catalogue without an angle, announce/recap, false balance, constant
  altitude): these are decisions for the author, not line edits.

## Applying changes to `.docx`

- If the `docx` skill is available, load it and apply the accepted proposals
  as **tracked changes** (author "epure"), replacing only the changed
  runs so styles, numbering and comments survive. Save as a new file
  (`<name>-humanized.docx`); never overwrite the original.
- Alternative the author may prefer: one Word comment per proposal, text
  untouched.
- Without the docx skill, deliver the proposals table and say that tracked
  changes need it. Do not rebuild the document with plain python-docx: that
  silently drops formatting.

## PDF specifics

- Text comes from `pdftotext` or `pypdf`. If a page yields almost no text,
  the PDF is scanned: OCR first (the `pdf-reading` skill covers it).
- Multi-column layouts and footnotes can scramble block order; check a
  rendered page before quoting a location.
- A retouched copy is delivered as `.docx` (or `.md`), never as an edited
  PDF, unless the user owns the source file.

## Long documents

- Over ~3,000 words: scan everything, then retouch section by section,
  hotspots first, and state coverage at the end ("sections 1–6 reviewed,
  7–9 not").
- One pass per section. A second pass removes variance and adds its own
  habits.

## Governance and technical documents (SDLC templates, specs, decisions)

Lists, tables, terse imperative sentences and headings are the native format.
Do not turn them into prose and do not "add voice". Look for: chatbot residue,
inflated significance, vague attribution, metadiscourse ("il est important de
noter"), anglicisms, invented certainty (a rule stated as measured when it is
an assumption), and the announce/recap shell. Keep every identifier, date,
version and checklist item exactly as written.
