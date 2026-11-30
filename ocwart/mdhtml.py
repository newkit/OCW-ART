"""A small Markdown → HTML renderer for the journals on the site (ART-PROJECT
§6.4): headings, paragraphs, lists, tables, `code`, **bold**, *italics* and
links – what journal.md uses. Everything is escaped; a link's target goes
through `link(target) -> url | None` (None: the text without a link), so
only known targets become links."""

from __future__ import annotations

import html
import re

_INLINE = re.compile(r"`([^`]+)`|\*\*(.+?)\*\*|\[([^\]]+)\]\(([^)\s]+)\)|(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])")


def inline(text: str, link=None) -> str:
    out, pos = [], 0
    for m in _INLINE.finditer(text):
        out.append(html.escape(text[pos:m.start()], quote=False))
        if m.group(1) is not None:
            out.append(f"<code>{html.escape(m.group(1), quote=False)}</code>")
        elif m.group(2) is not None:
            out.append(f"<strong>{inline(m.group(2), link)}</strong>")
        elif m.group(3) is not None:
            target = link(m.group(4)) if link else None
            label = inline(m.group(3), link)
            out.append(f'<a href="{html.escape(target, quote=True)}">{label}</a>' if target else label)
        else:
            out.append(f"<em>{inline(m.group(5), link)}</em>")
        pos = m.end()
    out.append(html.escape(text[pos:], quote=False))
    return "".join(out)


def _cells(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", s)]


def render(md: str, link=None, shift: int = 1, skip_sections: tuple[str, ...] = ()) -> str:
    """HTML of the Markdown; headings move down by `shift` levels (the page
    has its own h1); sections whose heading is in skip_sections are left
    out (with their content, up to the next heading of the same level)."""
    lines = md.splitlines()
    out: list[str] = []
    i, skip_level = 0, 0
    para: list[str] = []

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para), link) + "</p>")
            para.clear()
    while i < len(lines):
        line = lines[i]
        h = re.match(r"^(#{1,6})\s+(.*)$", line)
        if h:
            level = len(h.group(1))
            if skip_level and level > skip_level:
                i += 1
                continue
            skip_level = 0
            flush()
            if h.group(2).strip() in skip_sections:
                skip_level = level
                i += 1
                continue
            n = min(6, level + shift)
            out.append(f"<h{n}>{inline(h.group(2), link)}</h{n}>")
            i += 1
            continue
        if skip_level:
            i += 1
            continue
        if not line.strip():
            flush()
            i += 1
            continue
        if line.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{2,}", lines[i + 1]):
            flush()
            head = _cells(line)
            i += 2
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(_cells(lines[i]))
                i += 1
            out.append('<div class="tbl"><table><thead><tr>' + "".join(f"<th>{inline(c, link)}</th>" for c in head)
                       + "</tr></thead><tbody>" + "".join(
                           "<tr>" + "".join(f"<td>{inline(c, link)}</td>" for c in r) + "</tr>" for r in rows)
                       + "</tbody></table></div>")
            continue
        li = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", line)
        if li:
            flush()
            tag = "ol" if li.group(2)[0].isdigit() else "ul"
            items = []
            while i < len(lines):
                m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", lines[i])
                if m:
                    items.append(m.group(3))
                elif lines[i].startswith("  ") and lines[i].strip() and items:
                    items[-1] += " " + lines[i].strip()
                else:
                    break
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x, link)}</li>" for x in items) + f"</{tag}>")
            continue
        para.append(line.strip())
        i += 1
    flush()
    return "\n".join(out)
