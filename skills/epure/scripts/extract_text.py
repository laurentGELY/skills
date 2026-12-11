#!/usr/bin/env python3
"""Extract prose blocks from .md, .txt, .docx, .pdf and .html files.

Each block gets a stable id (P001, P002, ...) and a location (heading path,
page number or paragraph index) so that review proposals can point at it.

Usage:
    python3 extract_text.py FILE [--format md|json] [--include-code]

Only the standard library is required. python-docx and pypdf are used when
installed; otherwise the script falls back to zip/XML parsing (docx) or the
`pdftotext` command (pdf).
"""
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import zipfile
from dataclasses import asdict, dataclass, field
from pathlib import Path


@dataclass
class Block:
    id: str
    kind: str          # heading | para | list | table | quote | code | frontmatter
    text: str
    loc: str           # human-readable location
    line: int = 0      # 1-based source line (md/txt/html), 0 if unknown
    page: int = 0      # 1-based page (pdf), 0 if unknown
    level: int = 0     # heading level
    meta: dict = field(default_factory=dict)


# ---------------------------------------------------------------- markdown
FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
TABLE_ROW = re.compile(r"^\s*\|.*\|\s*$")


def extract_markdown(text: str) -> list[Block]:
    blocks: list[Block] = []
    lines = text.splitlines()
    i = 0
    heading_path: list[str] = []
    buf: list[str] = []
    buf_kind = "para"
    buf_line = 0

    def flush():
        nonlocal buf, buf_kind, buf_line
        if buf:
            joined = "\n".join(buf).strip()
            if joined:
                loc = " > ".join(heading_path) if heading_path else "(début)"
                blocks.append(Block("", buf_kind, joined, f"{loc} · l.{buf_line}", line=buf_line))
        buf, buf_kind, buf_line = [], "para", 0

    # YAML front matter
    if lines and lines[0].strip() == "---":
        j = 1
        while j < len(lines) and lines[j].strip() != "---":
            j += 1
        if j < len(lines):
            blocks.append(Block("", "frontmatter", "\n".join(lines[1:j]), "front matter", line=1))
            i = j + 1

    while i < len(lines):
        line = lines[i]
        if FENCE.match(line):
            flush()
            start = i
            fence = FENCE.match(line).group(1)
            i += 1
            while i < len(lines) and not lines[i].strip().startswith(fence):
                i += 1
            blocks.append(Block("", "code", "\n".join(lines[start + 1:i]), f"code · l.{start + 1}", line=start + 1))
            i += 1
            continue
        m = HEADING.match(line)
        if m:
            flush()
            level = len(m.group(1))
            title = m.group(2).strip().rstrip("#").strip()
            heading_path = heading_path[: level - 1] + [title]
            blocks.append(Block("", "heading", title, " > ".join(heading_path) + f" · l.{i + 1}", line=i + 1, level=level))
            i += 1
            continue
        if not line.strip():
            flush()
            i += 1
            continue
        kind = "para"
        if LIST_ITEM.match(line):
            kind = "list"
        elif TABLE_ROW.match(line):
            kind = "table"
        elif line.lstrip().startswith(">"):
            kind = "quote"
        if buf and kind != buf_kind and kind in ("list", "table") and buf_kind == "para":
            flush()
        if not buf:
            buf_kind, buf_line = kind, i + 1
        # list items: one block per item keeps locations precise
        if kind == "list" and buf and buf_kind == "list":
            flush()
            buf_kind, buf_line = kind, i + 1
        buf.append(line)
        i += 1
    flush()
    return blocks


# ---------------------------------------------------------------- docx
W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def extract_docx(path: Path) -> list[Block]:
    blocks: list[Block] = []
    try:
        import docx  # type: ignore

        d = docx.Document(str(path))
        heading_path: list[str] = []
        n = 0
        for p in d.paragraphs:
            n += 1
            t = p.text.strip()
            if not t:
                continue
            style = (p.style.name or "").lower() if p.style is not None else ""
            m = re.search(r"(heading|titre)\s*(\d)", style)
            if m or style in ("title", "titre"):
                level = int(m.group(2)) if m else 1
                heading_path = heading_path[: level - 1] + [t]
                blocks.append(Block("", "heading", t, " > ".join(heading_path) + f" · §{n}", level=level, meta={"para_index": n}))
            else:
                kind = "list" if "list" in style or "liste" in style else "para"
                loc = (" > ".join(heading_path) if heading_path else "(début)") + f" · §{n}"
                blocks.append(Block("", kind, t, loc, meta={"para_index": n, "style": p.style.name if p.style is not None else ""}))
        for ti, table in enumerate(d.tables, 1):
            for ri, row in enumerate(table.rows, 1):
                cells = [c.text.strip() for c in row.cells]
                if any(cells):
                    blocks.append(Block("", "table", " | ".join(cells), f"tableau {ti} · ligne {ri}"))
        return blocks
    except ImportError:
        pass
    # Fallback: parse word/document.xml directly
    import xml.etree.ElementTree as ET

    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    n = 0
    for p in root.iter(W_NS + "p"):
        n += 1
        t = "".join(x.text or "" for x in p.iter(W_NS + "t")).strip()
        if not t:
            continue
        style_el = p.find(f"{W_NS}pPr/{W_NS}pStyle")
        style = style_el.get(W_NS + "val", "") if style_el is not None else ""
        kind = "heading" if re.search(r"heading|titre", style, re.I) else "para"
        blocks.append(Block("", kind, t, f"§{n}", meta={"para_index": n, "style": style}))
    return blocks


# ---------------------------------------------------------------- pdf
def _pdf_pages(path: Path) -> list[str]:
    if shutil.which("pdftotext"):
        out = subprocess.run(["pdftotext", "-enc", "UTF-8", str(path), "-"], capture_output=True, text=True, check=False)
        if out.returncode == 0 and out.stdout.strip():
            return out.stdout.split("\f")
    try:
        import pypdf  # type: ignore

        reader = pypdf.PdfReader(str(path))
        return [(pg.extract_text() or "") for pg in reader.pages]
    except ImportError as exc:  # pragma: no cover
        raise SystemExit("PDF: install poppler-utils (pdftotext) or `pip install pypdf`") from exc


BULLET = re.compile(r"^\s*(?:[•▪◦‣∙·\-–*]|\d+[.)])\s+")


def _pdf_paragraphs(page: str) -> list[tuple[str, str]]:
    """Rebuild paragraphs: pdftotext rarely leaves blank lines, so a short line
    ending a sentence, a bullet, or a blank line starts a new block."""
    page = re.sub(r"(\w)-\n(\w)", r"\1\2", page)  # de-hyphenate
    lines = [ln.rstrip() for ln in page.splitlines()]
    widths = sorted(len(ln) for ln in lines if ln.strip())
    full = widths[int(len(widths) * 0.9)] if widths else 80
    paras: list[tuple[str, str]] = []
    cur: list[str] = []
    kind = "para"
    for ln in lines:
        s = ln.strip()
        if not s:
            if cur:
                paras.append((kind, " ".join(cur)))
            cur, kind = [], "para"
            continue
        if not cur and len(s) < 0.6 * full and not re.search(r"[.,;:!?»”…]$", s) and not BULLET.match(s):
            paras.append(("heading", s))  # short unpunctuated line at a block start
            continue
        if BULLET.match(s) and cur:
            paras.append((kind, " ".join(cur)))
            cur = []
        if BULLET.match(s):
            kind = "list"
        cur.append(s)
        if re.search(r"[.!?:»”…]$", s) and len(s) < 0.8 * full:
            paras.append((kind, " ".join(cur)))
            cur, kind = [], "para"
    if cur:
        paras.append((kind, " ".join(cur)))
    return paras


def extract_pdf(path: Path) -> list[Block]:
    blocks: list[Block] = []
    for pno, page in enumerate(_pdf_pages(path), 1):
        for kind, t in _pdf_paragraphs(page):
            t = t.strip()
            if len(t) < 2 or re.fullmatch(r"\d{1,4}", t) or not re.search(r"\w{2}", t):  # page numbers, stray bullets
                continue
            blocks.append(Block("", kind, t, f"p.{pno}", page=pno))
    return blocks


# ---------------------------------------------------------------- html
def extract_html(text: str) -> list[Block]:
    text = re.sub(r"(?is)<(script|style|svg|noscript)\b.*?</\1>", " ", text)
    blocks: list[Block] = []
    for m in re.finditer(r"(?is)<(h[1-6]|p|li|button|a|label|td|th|figcaption|blockquote|span|div)\b[^>]*>(.*?)</\1>", text):
        inner = re.sub(r"(?s)<[^>]+>", " ", m.group(2))
        t = re.sub(r"\s+", " ", html.unescape(inner)).strip()
        if len(t) < 2 or re.fullmatch(r"[\W\d_]+", t):
            continue
        line = text.count("\n", 0, m.start()) + 1
        tag = m.group(1).lower()
        kind = "heading" if tag.startswith("h") else ("list" if tag == "li" else "para")
        blocks.append(Block("", kind, t, f"<{tag}> · l.{line}", line=line, level=int(tag[1]) if kind == "heading" else 0))
    # de-duplicate nested matches (div > p): keep the first occurrence of identical text
    seen: set[str] = set()
    uniq = []
    for b in blocks:
        if b.text in seen:
            continue
        seen.add(b.text)
        uniq.append(b)
    return uniq


# ---------------------------------------------------------------- api
def extract(path: str | Path, include_code: bool = False) -> list[Block]:
    p = Path(path)
    ext = p.suffix.lower()
    if ext == ".docx":
        blocks = extract_docx(p)
    elif ext == ".pdf":
        blocks = extract_pdf(p)
    elif ext in (".html", ".htm"):
        blocks = extract_html(p.read_text(encoding="utf-8", errors="replace"))
    else:  # .md, .markdown, .txt and anything text-like
        blocks = extract_markdown(p.read_text(encoding="utf-8", errors="replace"))
    if not include_code:
        blocks = [b for b in blocks if b.kind not in ("code", "frontmatter")]
    for k, b in enumerate(blocks, 1):
        b.id = f"P{k:03d}"
    return blocks


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--include-code", action="store_true", help="keep code blocks and front matter")
    a = ap.parse_args()
    blocks = extract(a.file, a.include_code)
    if a.format == "json":
        json.dump([asdict(b) for b in blocks], sys.stdout, ensure_ascii=False, indent=1)
        print()
    else:
        for b in blocks:
            print(f"[{b.id}] ({b.kind} · {b.loc})\n{b.text}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
