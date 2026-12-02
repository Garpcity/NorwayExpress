#!/usr/bin/env python3
"""Render the environment documents into one static page."""

import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent

PAGES = [
    ("oversikt", "Oversikt", "README.md", "Miljøet"),
    ("samarbeid", "Samarbeid", "docs/samarbeidsgrunnlag.md", "Miljøet"),
    ("laering", "Læring", "docs/laering.md", "Miljøet"),
    ("omfang", "Omfang", "docs/omfang.md", "Miljøet"),
    ("veikart", "Veikart", "docs/veikart.md", "Miljøet"),
    ("bruk", "Bruk", "docs/bruksanvisning.md", "Miljøet"),
    ("kontrakt", "Kontrakt", "AGENTS.md", "Miljøet"),
    ("mal", "Slik startes et repo", "mal/prosjekt/README.md", "Mal"),
    ("mal-omfang", "Omfang i malen", "mal/prosjekt/docs/omfang.md", "Mal"),
    ("mal-veikart", "Veikart i malen", "mal/prosjekt/docs/veikart.md", "Mal"),
    ("mal-signaler", "Signaler i malen", "mal/prosjekt/docs/laering.md", "Mal"),
    ("mal-bruk", "Bruk i malen", "mal/prosjekt/docs/bruksanvisning.md", "Mal"),
    ("mal-kontrakt", "Kontrakt i malen", "mal/prosjekt/AGENTS.md", "Mal"),
]

IDS = {path: page_id for page_id, _label, path, _group in PAGES}
IDS["mal/prosjekt"] = "mal"


def resolve_link(current, url):
    if re.match(r"^[a-z]+:", url):
        return html.escape(url, quote=True)
    base = str(pathlib.PurePosixPath(current).parent)
    target = str(pathlib.PurePosixPath(base, url))
    target = str(pathlib.PurePosixPath(target))
    while "/./" in target:
        target = target.replace("/./", "/")
    parts = []
    for part in target.split("/"):
        if part == "..":
            if parts:
                parts.pop()
        elif part not in ("", "."):
            parts.append(part)
    target = "/".join(parts)
    page_id = IDS.get(target)
    if page_id:
        return "#" + page_id
    return html.escape(url, quote=True)


def inline(text, current):
    pieces = re.split(r"(`[^`]+`)", text)
    out = []
    for piece in pieces:
        if piece.startswith("`") and piece.endswith("`") and len(piece) >= 2:
            out.append("<code>" + html.escape(piece[1:-1]) + "</code>")
            continue
        escaped = html.escape(piece)
        def link(match):
            label = match.group(1)
            url = resolve_link(current, match.group(2))
            return f'<a href="{url}">{label}</a>'
        escaped = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, escaped)
        out.append(escaped)
    return "".join(out)


def render_markdown(source, current):
    lines = source.replace("\r\n", "\n").split("\n")
    blocks = []
    i = 0

    def flush_paragraph(buf):
        if buf:
            blocks.append("<p>" + inline(" ".join(buf), current) + "</p>")

    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            level = min(max(level, 1), 3)
            title = inline(line[level:].strip(), current)
            tag = "h1" if level == 1 else "h2" if level == 2 else "h3"
            blocks.append(f"<{tag}>{title}</{tag}>")
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            parsed = []
            for row in rows:
                if re.match(r"^\|\s*-+", row):
                    continue
                cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
                parsed.append(cells)
            if not parsed:
                continue
            head, body = parsed[0], parsed[1:]
            thead = "".join(f"<th>{inline(cell, current)}</th>" for cell in head)
            body_html = []
            for cells in body:
                tds = "".join(f"<td>{inline(cell, current)}</td>" for cell in cells)
                body_html.append(f"<tr>{tds}</tr>")
            blocks.append(
                "<div class='table-wrap'><table><thead><tr>"
                + thead
                + "</tr></thead><tbody>"
                + "".join(body_html)
                + "</tbody></table></div>"
            )
            continue
        if re.match(r"^[-*] ", line):
            items = []
            while i < len(lines) and re.match(r"^[-*] ", lines[i]):
                items.append("<li>" + inline(lines[i][2:].strip(), current) + "</li>")
                i += 1
            blocks.append("<ul>" + "".join(items) + "</ul>")
            continue
        if re.match(r"^\d+\. ", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\. ", lines[i]):
                text = re.sub(r"^\d+\. ", "", lines[i])
                items.append("<li>" + inline(text.strip(), current) + "</li>")
                i += 1
            blocks.append("<ol>" + "".join(items) + "</ol>")
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "|", "-")) and not re.match(r"^\d+\. ", lines[i]):
            buf.append(lines[i].strip())
            i += 1
        flush_paragraph(buf)
    return "\n".join(blocks)


def main():
    groups = []
    rendered = []
    for page_id, label, path, group in PAGES:
        if not groups or groups[-1][0] != group:
            groups.append((group, []))
        groups[-1][1].append((page_id, label))
        body = render_markdown((ROOT / path).read_text(encoding="utf-8"), path)
        rendered.append(f"<section id='{page_id}'>{body}</section>")

    nav = []
    for group, items in groups:
        links = "".join(f"<a href='#{page_id}'>{html.escape(label)}</a>" for page_id, label in items)
        nav.append(f"<p class='group'>{html.escape(group)}</p><nav>{links}</nav>")

    page = f"""<!DOCTYPE html>
<html lang="no">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Utviklingsmiljøet</title>
  <style>
    :root {{
      color-scheme: light;
      --bg: #f4f1ea;
      --paper: #fffcf7;
      --ink: #1c1915;
      --muted: #5e584f;
      --line: #e2dbd0;
      --accent: #234036;
      --nav: 15.5rem;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: var(--bg);
      color: var(--ink);
      font: 17px/1.55 "Iowan Old Style", Palatino, "Palatino Linotype", Georgia, serif;
    }}
    a {{ color: var(--accent); }}
    .shell {{
      display: grid;
      grid-template-columns: var(--nav) minmax(0, 1fr);
      min-height: 100vh;
    }}
    aside {{
      position: sticky;
      top: 0;
      align-self: start;
      height: 100vh;
      overflow: auto;
      padding: 1.4rem 1rem 2rem 1.2rem;
      border-right: 1px solid var(--line);
      background: var(--bg);
    }}
    aside h1 {{
      font: 600 15px/1.3 system-ui, sans-serif;
      letter-spacing: 0.01em;
      margin: 0 0 1rem;
    }}
    .group {{
      margin: 1rem 0 0.25rem;
      font: 600 11px/1.2 system-ui, sans-serif;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--muted);
    }}
    aside nav {{ display: flex; flex-direction: column; gap: 0.15rem; }}
    aside nav a {{
      color: var(--ink);
      text-decoration: none;
      font: 14px/1.3 system-ui, sans-serif;
      padding: 0.28rem 0.4rem;
      border-radius: 4px;
    }}
    aside nav a:hover {{ background: #e8e2d8; }}
    main {{ padding: 2.2rem 1.4rem 4rem; }}
    article {{
      max-width: 44rem;
      margin: 0 auto;
      background: var(--paper);
      border: 1px solid var(--line);
      padding: 1.2rem 1.3rem 2rem;
    }}
    section + section {{
      margin-top: 2.4rem;
      padding-top: 1.6rem;
      border-top: 1px solid var(--line);
    }}
    h1, h2, h3 {{ font-family: system-ui, sans-serif; line-height: 1.25; }}
    h1 {{ font-size: 1.7rem; margin: 0 0 0.6rem; }}
    h2 {{ font-size: 1.15rem; margin: 1.5rem 0 0.45rem; }}
    h3 {{ font-size: 1rem; margin: 1.1rem 0 0.35rem; }}
    p {{ margin: 0.55rem 0; }}
    ul, ol {{ margin: 0.4rem 0 0.7rem; padding-left: 1.2rem; }}
    code {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 0.86em;
      background: #efeae2;
      padding: 0.05em 0.28em;
    }}
    .table-wrap {{ overflow-x: auto; margin: 0.7rem 0 1rem; }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font: 14px/1.4 system-ui, sans-serif;
    }}
    th, td {{
      text-align: left;
      vertical-align: top;
      border-bottom: 1px solid var(--line);
      padding: 0.45rem 0.5rem 0.45rem 0;
    }}
    th {{ font-size: 12px; letter-spacing: 0.03em; color: var(--muted); }}
    @media (max-width: 800px) {{
      .shell {{ display: block; }}
      aside {{
        position: sticky;
        top: 0;
        height: auto;
        border-right: 0;
        border-bottom: 1px solid var(--line);
        z-index: 1;
      }}
      aside nav {{ flex-direction: row; flex-wrap: wrap; }}
      main {{ padding: 1rem 0.7rem 3rem; }}
      article {{ padding: 1rem 0.9rem 1.6rem; }}
    }}
  </style>
</head>
<body>
  <div class="shell">
    <aside>
      <h1>Utviklingsmiljøet</h1>
      {''.join(nav)}
    </aside>
    <main>
      <article>
        {''.join(rendered)}
      </article>
    </main>
  </div>
</body>
</html>
"""
    (ROOT / "index.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
