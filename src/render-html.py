#!/usr/bin/env python3
"""Render outputs/sample-N-complete.md files as themed HTML pages with a "Northwind App" header.

Usage:
    python src/render-html.py                 # all outputs/sample-*-complete.md
    python src/render-html.py --input outputs/sample-1-complete.md
"""
import argparse
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADER_TEXT = "Northwind App"

STYLE = """
  :root { --brand: #1d4ed8; --brand-dark: #1e3a8a; --ink: #0f172a; --muted: #64748b;
          --card: #ffffff; --page: #eef2ff; --accent: #e0e7ff; }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: "Segoe UI", system-ui, sans-serif; color: var(--ink); background: var(--page); }
  header { background: linear-gradient(135deg, var(--brand-dark), var(--brand)); color: #fff; padding: 1.5rem 2rem; }
  header .app { font-size: 1.6rem; font-weight: 700; letter-spacing: .02em; }
  header .sub { opacity: .85; font-size: .9rem; margin-top: .2rem; }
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


def md_to_body(md):
    """Convert the limited Markdown the pipeline writes: #, ##, - bullets, and paragraphs."""
    out, in_list = [], False
    for line in md.splitlines():
        if line.startswith("- "):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"  <li>{html.escape(line[2:])}</li>")
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        if line.startswith("## "):
            out.append(f"<h2>{html.escape(line[3:])}</h2>")
        elif line.startswith("# "):
            out.append(f"<h1>{html.escape(line[2:])}</h1>")
        elif line.strip():
            out.append(f"<p>{html.escape(line)}</p>")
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
    # The consolidated page opens collapsed; per-sample pages stay expanded.
    open_attr = "" if md_path.stem == "consolidcomplete" else " open"
    if sections:
        content = "\n".join(
            f'<details{open_attr}>\n<summary>{html.escape(name)}</summary>\n{md_to_body(body)}\n</details>'
            for name, body in sections
        )
    else:
        content = '<p class="empty">No completed changes.</p>'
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
  <div class="app">{html.escape(HEADER_TEXT)}</div>
  <div class="sub">Release notes</div>
</header>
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


def combine(sources, target):
    """Write one consolidcomplete.md with a section per product, in sample order."""
    parts = [p.read_text(encoding="utf-8").rstrip() for p in sources]
    target.write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    return target


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", help="one -complete.md file; default: all outputs/sample-*-complete.md plus the combined consolidcomplete.md")
    p.add_argument("--out", default=str(ROOT / "outputs" / "html"))
    args = p.parse_args()

    outputs = ROOT / "outputs"
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    if args.input:
        inputs = [Path(args.input)]
    else:
        sources = sorted(outputs.glob("sample-*-complete.md"))
        inputs = sources + [combine(sources, outputs / "consolidcomplete.md")]
    for path in inputs:
        target = out / (path.stem + ".html")
        target.write_text(render(path), encoding="utf-8")
        print(f"Wrote {target}")


if __name__ == "__main__":
    main()
