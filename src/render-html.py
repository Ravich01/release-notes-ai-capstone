#!/usr/bin/env python3
"""Render outputs/sample-N-complete.md files as themed HTML pages with a "Northwind App" header.

Usage:
    python src/render-html.py                 # all outputs/sample-*-complete.md
    python src/render-html.py --input outputs/sample-1-complete.md
"""
import argparse
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADER_TEXT = "Northwind App"
# Section headings as shown in the HTML. The markdown keeps its own wording.
HTML_HEADINGS = {"Fixed": "Fixed Issues"}
# Jira site for ticket links. Each KAN-n key in the text links to JIRA_BROWSE/KAN-n.
JIRA_BROWSE = "https://ravi-chandran-iyer.atlassian.net/jira/browse"
TICKET_KEY = re.compile(r"\b(KAN-\d+)\b")

STYLE = """
  :root { --brand: #1d4ed8; --brand-dark: #1e3a8a; --ink: #0f172a; --muted: #64748b;
          --card: #ffffff; --page: #eef2ff; --accent: #e0e7ff; }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: "Segoe UI", system-ui, sans-serif; color: var(--ink); background: var(--page); }
  header { background: linear-gradient(135deg, var(--brand-dark), var(--brand)); color: #fff; padding: 1.5rem 2rem; }
  header .app { font-size: 1.6rem; font-weight: 700; letter-spacing: .02em; }
  header .sub { opacity: .85; font-size: .9rem; margin-top: .2rem; }
  header { display: flex; justify-content: space-between; align-items: center; gap: 1rem; }
  header .status { font-size: 1.3rem; font-weight: 700; letter-spacing: .02em; white-space: nowrap; }
  main { max-width: 820px; margin: 2rem auto; padding: 0 1rem; }
  .card { background: var(--card); border-radius: 12px; box-shadow: 0 4px 18px rgba(15,23,42,.08); padding: 1.75rem 2rem; }
  h1 { font-size: 1.4rem; color: var(--brand-dark); margin: 0 0 1rem; }
  h2 { font-size: 1.05rem; color: #fff; background: var(--brand); display: inline-block;
       padding: .25rem .75rem; border-radius: 999px; margin: 1.5rem 0 .6rem; }
  ul { list-style: none; padding: 0; margin: 0; }
  li { padding: .7rem .9rem; margin-bottom: .5rem; background: var(--accent); border-left: 4px solid var(--brand); border-radius: 6px; }
  p.empty { color: var(--muted); font-style: italic; }
  footer { text-align: center; color: var(--muted); font-size: .8rem; margin: 2rem 0; }
  .toolbar { max-width: 820px; margin: 1.5rem auto 0; padding: 0 1rem; display: flex; gap: .5rem; justify-content: flex-end; }
  .toolbar button { background: var(--brand); color: #fff; border: 0; border-radius: 6px; padding: .4rem .9rem; cursor: pointer; font: inherit; }
  .toolbar button:hover { background: var(--brand-dark); }
  details { margin-bottom: 1rem; }
  details + details { border-top: 1px solid #dbe3f5; padding-top: 1rem; }
  summary { cursor: pointer; font-size: 1.2rem; font-weight: 700; color: var(--brand-dark); list-style: none; padding: .25rem 0; }
  summary::-webkit-details-marker { display: none; }
  summary::before { content: "\\25B8"; display: inline-block; margin-right: .5rem; transition: transform .15s; }
  details[open] > summary::before { transform: rotate(90deg); }
"""


JIRA_TAG = re.compile(r"\s*<!--jira:(KAN-\d+)-->")


def ticket_link(key):
    return f'<a href="{JIRA_BROWSE}/{key}" target="_blank" rel="noopener">{key}</a>'


def linkify(text):
    """Escape text, then turn each KAN-n ticket key into a link to Jira.

    A hidden <!--jira:KAN-n--> tag from the build adds a link at the end of the item
    when the item text does not already show that key.
    """
    tag = JIRA_TAG.search(text)
    text = JIRA_TAG.sub("", text)
    body = TICKET_KEY.sub(lambda m: ticket_link(m.group(1)), html.escape(text))
    if tag and not TICKET_KEY.search(text):
        body += f" ({ticket_link(tag.group(1))})"
    return body


def md_to_body(md):
    """Convert the limited Markdown the pipeline writes: #, ##, - bullets, and paragraphs."""
    out, in_list = [], False
    for line in md.splitlines():
        if line.startswith("- "):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"  <li>{linkify(line[2:])}</li>")
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        if line.startswith("## "):
            heading = HTML_HEADINGS.get(line[3:].strip(), line[3:])
            out.append(f"<h2>{html.escape(heading)}</h2>")
        elif line.startswith("# "):
            out.append(f"<h1>{html.escape(line[2:])}</h1>")
        elif line.strip():
            out.append(f"<p>{linkify(line)}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def split_sections(md):
    """Split on '# ' headings. Returns [(title, body_markdown)], one per product."""
    sections, title, body = [], None, []
    for line in md.splitlines():
        if line.startswith("# "):
            if title is not None:
                sections.append((title, "\n".join(body)))
            title, body = line[2:].strip(), []
        elif title is not None:
            body.append(line)
    if title is not None:
        sections.append((title, "\n".join(body)))
    return sections


def render(md_path):
    md = md_path.read_text(encoding="utf-8")
    sections = split_sections(md)
    title = sections[0][0] if sections else md_path.stem
    # Every consolidated page opens with its product sections collapsed.
    open_attr = ""
    if sections:
        content = "\n".join(
            f'<details{open_attr}>\n<summary>{html.escape(name)}</summary>\n{md_to_body(body)}\n</details>'
            for name, body in sections
        )
    else:
        content = '<p class="empty">No completed changes.</p>'
    status = STATUS_LABELS.get(md_path.stem)
    status_line = f'  <div class="status">{html.escape(status)}</div>\n' if status else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(HEADER_TEXT)} - {html.escape(title)}</title>
<style>{STYLE}</style>
</head>
<body>
<header>
  <div>
    <div class="app">{html.escape(HEADER_TEXT)}</div>
    <div class="sub">Release notes</div>
  </div>
{status_line}</header>
<main>
  <div class="toolbar">
    <button onclick="setAll(true)">Expand all</button>
    <button onclick="setAll(false)">Collapse all</button>
  </div>
  <div class="card">
{content}
  </div>
  <footer>{html.escape(HEADER_TEXT)} release notes</footer>
</main>
<script>
function setAll(open) {{
  document.querySelectorAll('details').forEach(d => d.open = open);
}}
</script>
</body>
</html>
"""


CONSOLIDATED_MD = ["consolidcomplete", "consolidreview", "consoliddraft", "consoliprogress"]
# Status shown in bold under the header. Complete pages have no label.
STATUS_LABELS = {"consolidreview": "In Review", "consoliddraft": "In Draft", "consoliprogress": "In Progress"}


def main():
    p = argparse.ArgumentParser(description="Render the four consolidated markdown files as HTML. Per-sample HTML is not produced.")
    p.add_argument("--out", default=str(ROOT / "outputs" / "html"))
    args = p.parse_args()

    outputs = ROOT / "outputs"
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    # Per-sample HTML is no longer produced; remove any left from earlier runs.
    for stale in out.glob("sample-*-complete.html"):
        stale.unlink()
        print(f"Removed {stale}")

    for stem in CONSOLIDATED_MD:
        source = outputs / f"{stem}.md"
        target = out / f"{stem}.html"
        target.write_text(render(source), encoding="utf-8")
        print(f"Wrote {target}")


if __name__ == "__main__":
    main()
