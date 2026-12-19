#!/usr/bin/env python3
"""Render the public Methodology and Licence plan pages from their Markdown sources.

METHODOLOGY.md  -> site/methodology.html
LICENCE-PLAN.md -> site/licence-plan.html

Supports the Markdown actually used in those files: headings, paragraphs, ordered
and unordered lists, pipe tables (rendered as real <table> elements), **bold**,
*emphasis*, `code`, and [links](url). The page shell (header, navigation,
disclaimers, footer) of the existing HTML file is kept; only the document body
between the top disclaimer and </main> is replaced.

Usage: python3 scripts/render_doc_pages.py [--check]
  --check  exit 1 if a rendered page differs from the committed HTML (no writes)
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = [
    ("METHODOLOGY.md", "site/methodology.html"),
    ("LICENCE-PLAN.md", "site/licence-plan.html"),
]
E = lambda s: html.escape(s, quote=False)


def inline(text):
    out = []
    pos = 0
    token = re.compile(r"`([^`]+)`|\[([^\]]+)\]\(([^)\s]+)\)|\*\*(.+?)\*\*|\*(?!\s)(.+?)(?<!\s)\*")
    for m in token.finditer(text):
        out.append(E(text[pos:m.start()]))
        if m.group(1) is not None:
            out.append(f"<code>{E(m.group(1))}</code>")
        elif m.group(2) is not None:
            href = m.group(3)
            if not re.match(r"^(https?:|mailto:|#)", href):
                # Link repository Markdown to the matching public page where one exists;
                # other repository files are one level above site/.
                mapped = {"site/changelog.html": "changelog.html", "CHANGELOG.md": "changelog.html",
                          "METHODOLOGY.md": "methodology.html", "LICENCE-PLAN.md": "licence-plan.html"}.get(href)
                href = mapped or (href if href.startswith("../") else "../" + href)
            out.append(f'<a href="{html.escape(href, quote=True)}">{inline(m.group(2))}</a>')
        elif m.group(4) is not None:
            out.append(f"<strong>{inline(m.group(4))}</strong>")
        else:
            out.append(f"<em>{inline(m.group(5))}</em>")
        pos = m.end()
    out.append(E(text[pos:]))
    return "".join(out)


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def is_sep(line):
    return bool(re.match(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$", line))


def render(md):
    lines = md.splitlines()
    out = []
    i = 0
    para = []

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(p.strip() for p in para)) + "</p>")
            para.clear()

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            flush(); i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            flush()
            level = len(m.group(1))
            if level > 1:  # the page shell already carries the h1 title
                out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1; continue
        if s.startswith("|") and i + 1 < len(lines) and is_sep(lines[i + 1]):
            flush()
            head = split_row(s)
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i])); i += 1
            t = ['<div class="table-wrap doc-table">', "<table class=\"cmp\">", "<thead><tr>"
                 + "".join(f"<th scope=\"col\">{inline(c)}</th>" for c in head) + "</tr></thead>", "<tbody>"]
            for r in rows:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t += ["</tbody>", "</table>", "</div>"]
            out.append("\n".join(t)); continue
        if re.match(r"^\d+\.\s+", s) or re.match(r"^[-*]\s+", s):
            flush()
            ordered = bool(re.match(r"^\d+\.\s+", s))
            items = []
            while i < len(lines):
                cur = lines[i].strip()
                mm = re.match(r"^(?:\d+\.|[-*])\s+(.*)$", cur)
                if not mm or (bool(re.match(r"^\d+\.\s+", cur)) != ordered):
                    break
                items.append(mm.group(1)); i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>\n" + "\n".join(f"<li>{inline(it)}</li>" for it in items) + f"\n</{tag}>")
            continue
        para.append(s); i += 1
    flush()
    return "\n".join(out) + "\n"


def splice(page_html, body):
    start_marker = "</aside>"
    a = page_html.index(start_marker, page_html.index('<main')) + len(start_marker)
    b = page_html.index("</main>", a)
    return page_html[:a] + "\n" + body + "  " + page_html[b:]


def main(argv):
    check = "--check" in argv
    stale = 0
    for src, dst in PAGES:
        body = render((ROOT / src).read_text(encoding="utf-8"))
        old = (ROOT / dst).read_text(encoding="utf-8")
        new = splice(old, body)
        if new != old:
            stale += 1
            if check:
                print(f"OUT OF DATE {dst} (differs from {src})")
            else:
                (ROOT / dst).write_text(new, encoding="utf-8")
                print(f"rendered {dst} from {src}")
        else:
            print(f"up to date {dst}")
    return 1 if (check and stale) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
