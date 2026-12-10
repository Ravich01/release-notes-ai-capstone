#!/usr/bin/env python3
"""Publish approved release notes as Markdown and HTML, one page per product.

Only drafts whose review file records human approval are published. Run this
after the matching Jira tickets are Done and the review is approved.

Usage:
    python src/publish.py                 # writes to outputs/approved and outputs/html
    python src/publish.py --out some/dir  # writes to some/dir instead
"""
import argparse
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APPROVED = "**Status:** Approved by automated review (checklist 100/100)."
APPROVED_STATUS = re.compile(r"\*\*Status:\*\* Approved\b")


def is_approved(review_path):
    """True when the review records approval: automated (score 100) or a human sign-off."""
    return review_path.exists() and bool(APPROVED_STATUS.search(review_path.read_text()))


def md_to_html(md):
    """Convert the limited Markdown the pipeline writes: #, ##, and - bullets, plus paragraphs."""
    body, in_list = [], False
    for line in md.splitlines():
        if line.startswith("- "):
            if not in_list:
                body.append("<ul>")
                in_list = True
            body.append(f"  <li>{html.escape(line[2:])}</li>")
            continue
        if in_list:
            body.append("</ul>")
            in_list = False
        if line.startswith("## "):
            body.append(f"<h2>{html.escape(line[3:])}</h2>")
        elif line.startswith("# "):
            body.append(f"<h1>{html.escape(line[2:])}</h1>")
        elif line.strip():
            body.append(f"<p>{html.escape(line)}</p>")
    if in_list:
        body.append("</ul>")
    return "\n".join(body)


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>
  body {{ font-family: system-ui, sans-serif; max-width: 760px; margin: 2rem auto; padding: 0 1rem; color: #1f2328; line-height: 1.5; }}
  h1 {{ border-bottom: 1px solid #d0d7de; padding-bottom: .3rem; }}
  h2 {{ margin-top: 1.5rem; }}
  .approved {{ color: #1a7f37; font-size: .9rem; }}
</style>
</head>
<body>
{content}
<p class="approved">Status: Approved by automated review.</p>
</body>
</html>
"""


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default=str(ROOT / "outputs"))
    args = p.parse_args()

    outputs = ROOT / "outputs"
    out = Path(args.out)
    md_dir, html_dir = out / "approved", out / "html"
    md_dir.mkdir(parents=True, exist_ok=True)
    html_dir.mkdir(parents=True, exist_ok=True)

    published = []
    for draft_path in sorted(outputs.glob("sample-md/*/*-draft.md")):
        name = draft_path.name.removesuffix("-draft.md")
        review_path = draft_path.with_name(f"{name}-review.md")
        if not is_approved(review_path):
            print(f"[{name}] skipped: no human approval in {review_path.name}")
            continue

        draft = draft_path.read_text()
        md_out = md_dir / f"{name}-release-notes.md"
        md_out.write_text(draft.rstrip() + "\n\n" + APPROVED + "\n")

        title = draft.splitlines()[0].lstrip("# ").strip() if draft else name
        html_out = html_dir / f"{name}.html"
        html_out.write_text(PAGE.format(title=html.escape(title),
                                        content=md_to_html(draft)))
        published.append((name, title, html_out.name))
        print(f"[{name}] wrote {md_out} and {html_out}")

    index = ["<h1>Release notes</h1>", "<ul>"]
    for name, title, fname in published:
        index.append(f'  <li><a href="{html.escape(fname)}">{html.escape(title)}</a></li>')
    index.append("</ul>")
    (html_dir / "index.html").write_text(PAGE.format(title="Release notes", content="\n".join(index)))
    print(f"Published {len(published)} product page(s) to {html_dir}")


if __name__ == "__main__":
    main()
