#!/usr/bin/env python3
"""Render the four consolidated markdown files in outputs/consoli_md/ as themed HTML pages
with a "Northwind ERP App" header. Writes to outputs/consolid_html/ by default.

Also writes rnitems.html, the entry page. It has a search box that finds items across all four pages.

Usage:
    python src/render-html.py                 # all four outputs/consoli_md/consolid*.md
    python src/render-html.py --out some/dir  # write the HTML elsewhere
"""
import argparse
import datetime
import functools
import html
import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONSOLI_MD = ROOT / "outputs" / "consoli_md"
HEADER_TEXT = "Northwind ERP App"
# The product version shown on the complete pages. It is the only version on them.
# The version in each samples/*-changes.json file is not shown.
PRODUCT_VERSION = "26.12"
# Release date of the Northwind ERP App release shown on the complete pages (ISO date).
RELEASE_DATE = "2026-12-28"
NUMBER_WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
# Section headings as shown in the HTML. The markdown keeps its own wording.
HTML_HEADINGS = {"Fixed": "Fixed Issues"}
# Jira site for ticket links. Each KAN-n key in the text links to JIRA_BROWSE/KAN-n.
JIRA_BROWSE = "https://ravi-chandran-iyer.atlassian.net/jira/browse"
TICKET_KEY = re.compile(r"\b(KAN-\d+)\b")

STYLE = """
  :root { --brand: #1d4ed8; --brand-dark: #1e3a8a; --ink: #0f172a; --muted: #64748b;
          --card: #ffffff; --page: #f1f5fb; --line: #e2e8f0; --accent: #e0e7ff;
          --new: #15803d; --improve: #1d4ed8; --fixed: #b45309; --known: #be123c; --breaking: #7e22ce; --neutral: #475569; }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: "Segoe UI", system-ui, sans-serif; color: var(--ink); min-height: 100vh;
         background: radial-gradient(circle at top right, #dbe7ff, var(--page) 45%); }
  header { display: flex; justify-content: space-between; align-items: center; gap: 1rem; color: #fff;
           padding: 1.6rem 2.2rem; background: linear-gradient(120deg, var(--brand-dark), var(--brand) 60%, #3b82f6);
           box-shadow: 0 6px 20px rgba(30,58,138,.25); }
  header .app { font-size: 1.6rem; font-weight: 700; letter-spacing: .02em; }
  header .sub { opacity: .85; font-size: .8rem; margin-top: .25rem; text-transform: uppercase; letter-spacing: .14em; }
  header .status { font-size: 1rem; font-weight: 700; white-space: nowrap; padding: .3rem .95rem; border-radius: 999px;
                   background: rgba(255,255,255,.16); border: 1px solid rgba(255,255,255,.4); }
  main { max-width: 900px; margin: 2rem auto; padding: 0 1rem; }
  .card { background: var(--card); border-radius: 16px; box-shadow: 0 6px 24px rgba(15,23,42,.08); padding: 1.5rem 1.75rem; }
  h1 { font-size: 1.4rem; color: var(--brand-dark); margin: 0 0 1rem; }
  .release-info { margin-bottom: 1.5rem; padding: 1.25rem 1.5rem; border-radius: 14px; border: 1px solid var(--line); background: linear-gradient(135deg, #ffffff, #eef4ff); }
  .release-info .intro { font-size: 1.05rem; margin: 0 0 .75rem; }
  .release-info dl { display: grid; grid-template-columns: max-content 1fr; gap: .3rem 1rem; margin: 0; }
  .release-info dt { color: var(--muted); }
  .release-info dd { margin: 0; }
  .release-info h3 { color: var(--brand-dark); font-size: 1rem; margin: 1rem 0 .4rem; }
  .release-info table { border-collapse: collapse; width: 100%; font-size: .95rem; background: #fff; border-radius: 8px; overflow: hidden; }
  .release-info th, .release-info td { text-align: left; padding: .4rem .7rem; border-bottom: 1px solid var(--line); }
  .release-info th { color: var(--brand-dark); }
  .release-info thead th { background: var(--accent); }
  .release-info tbody tr:nth-child(even) td { background: #f8faff; }
  .release-info .stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: .75rem; margin: .75rem 0 1rem; }
  .release-info .stat { background: #fff; border-radius: 10px; padding: .75rem 1rem; box-shadow: 0 2px 8px rgba(15,23,42,.06); border-top: 3px solid var(--brand); }
  .release-info .stat .label { display: block; color: var(--muted); font-size: .72rem; text-transform: uppercase; letter-spacing: .08em; }
  .release-info .stat .value { display: block; color: var(--brand-dark); font-size: 1.3rem; margin-top: .2rem; }
  p.empty { color: var(--muted); font-style: italic; }
  /* Jira links open in a new tab. Make them easy to see on the item background. */
  a[target="_blank"] { color: #0b3d91; font-weight: 700; text-decoration: underline; white-space: nowrap; }
  a[target="_blank"]:hover { color: var(--brand-dark); background: #fff; border-radius: 3px; }
  footer { text-align: center; color: var(--muted); font-size: .8rem; margin: 2rem 0; }
  .toolbar { max-width: 900px; margin: 1.5rem auto 0; padding: 0 1rem; display: flex; gap: .5rem; justify-content: flex-end; flex-wrap: wrap; }
  .toolbar button { background: #fff; color: var(--brand-dark); border: 1px solid #c7d2fe; border-radius: 999px; padding: .4rem 1rem; cursor: pointer; font: inherit; box-shadow: 0 1px 3px rgba(15,23,42,.06); }
  .toolbar button:hover { background: var(--brand); color: #fff; }
  .toolbar input { flex: 1; min-width: 180px; max-width: 320px; padding: .4rem .8rem; font: inherit;
                   border: 1px solid #c9d2e3; border-radius: 999px; }
  .toolbar input:focus { outline: 2px solid var(--brand); border-color: transparent; }
  .toolbar .count { margin-right: auto; align-self: center; color: var(--muted); font-size: .85rem; }
  .hidden { display: none !important; }
  summary { cursor: pointer; list-style: none; }
  summary::-webkit-details-marker { display: none; }
  summary::before { content: "\\25B8"; display: inline-block; color: var(--brand); font-size: 1.25em; line-height: 1; transition: transform .15s; }
  details[open] > summary::before { transform: rotate(90deg); }
  /* Chip: a count, shown at the right of a module or item group. */
  .chip { margin-left: auto; min-width: 2rem; padding: .12rem .65rem; border-radius: 999px; text-align: center;
          font-size: .8rem; color: #fff; background: var(--tone, var(--neutral)); }
  .chip.big { background: var(--brand); font-size: .85rem; }
  /* A module (product): one collapsible card, closed by default. */
  details.module { margin: 0 0 1rem; background: #fff; border: 1px solid var(--line); border-radius: 14px; overflow: hidden;
                   box-shadow: 0 2px 10px rgba(15,23,42,.05); }
  details.module > summary { display: flex; align-items: center; gap: .6rem; padding: .95rem 1.2rem; border-left: 6px solid var(--brand);
                             background: linear-gradient(90deg, #f5f8ff, #ffffff); }
  details.module > summary:hover { background: #eef4ff; }
  details.module[open] > summary { border-bottom: 1px solid var(--line); }
  details.module > .mbody { padding: .6rem 1rem 1rem; }
  .mtitle { font-size: 1.1rem; font-weight: 700; color: var(--brand-dark); }
  /* A group inside a module (What's New, Improvements, Fixed, ...): collapsible, closed by default. */
  details.group { --tone: var(--neutral); margin: .6rem 0 0; background: #fbfcff; border: 1px solid var(--line);
                  border-left: 5px solid var(--tone); border-radius: 10px; }
  details.group.new { --tone: var(--new); }
  details.group.improve { --tone: var(--improve); }
  details.group.fixed { --tone: var(--fixed); }
  details.group.known { --tone: var(--known); }
  details.group.breaking { --tone: var(--breaking); }
  details.group > summary { display: flex; align-items: center; gap: .6rem; padding: .6rem .9rem; }
  details.group > summary:hover { background: #f3f6ff; }
  details.group > summary::before { color: var(--tone); }
  details.group h2 { margin: 0; font-size: 1rem; color: var(--tone); }
  details.group > ul, details.group > p { margin: 0; padding: 0 .9rem .85rem; }
  ul.items { list-style: none; margin: 0; padding: 0; }
  li { padding: .6rem .8rem; margin-bottom: .45rem; background: #fff; border: 1px solid var(--line);
       border-left: 4px solid var(--tone, var(--brand)); border-radius: 8px; line-height: 1.5; }
  li em { display: block; margin-top: .25rem; color: #9a3412; font-style: normal; font-size: .88em; }
  @media print {
    body { background: #fff; }
    header { background: #fff; color: var(--ink); border-bottom: 2px solid var(--brand); box-shadow: none; }
    header .status { border-color: var(--brand); }
    main { max-width: none; margin: 1rem 0; padding: 0; }
    .toolbar, footer { display: none; }
    .card { box-shadow: none; padding: 0; }
    details.module, details.group, li { break-inside: avoid-page; box-shadow: none; }
    h2, .chip { print-color-adjust: exact; -webkit-print-color-adjust: exact; }
  }
  /* Bold only where the text has <b>. Headings, summaries, links and labels are normal weight. */
  body * { font-weight: 400 !important; }
  body b { font-weight: 700 !important; }
"""


JIRA_TAG = re.compile(r"\s*<!--jira:(KAN-\d+)-->")
# A ticket reference in the text, with its brackets and the space before it.
TICKET_REF = re.compile(r"\s*\(?\bKAN-\d+\)?")
# In the live page, only these sections keep Jira links. Headings as written in the markdown.
LIVE_LINK_SECTIONS = {"Fixed", "Known Issues"}


def ticket_link(key):
    return f'<a href="{JIRA_BROWSE}/{key}" target="_blank" rel="noopener">{key}</a>'


def escape_text(text):
    """Escape text, but let <b> and </b> through as real bold tags. They are the only bold in the HTML."""
    return html.escape(text).replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>")


def linkify(text, linked=True):
    """Escape text, then turn each KAN-n ticket key into a link to Jira.

    A hidden <!--jira:KAN-n--> tag from the build adds a link at the end of the item
    when the item text does not already show that key.
    When linked is False, the item has no ticket reference at all: the tag and any
    "(KAN-n)" text are removed.
    """
    if not linked:
        return escape_text(TICKET_REF.sub("", JIRA_TAG.sub("", text)).strip())
    tag = JIRA_TAG.search(text)
    text = JIRA_TAG.sub("", text)
    body = TICKET_KEY.sub(lambda m: ticket_link(m.group(1)), escape_text(text))
    if tag and not TICKET_KEY.search(text):
        body += f" ({ticket_link(tag.group(1))})"
    return body


def section_groups(md):
    """Split one product's markdown on its '## ' headings: [(heading, [line, ...])].

    The heading is None for lines before the first heading. A group with no content is left out.
    Both the page and the search index use this, so the group numbers match."""
    groups = [[None, []]]
    for line in md.splitlines():
        if line.startswith("## "):
            groups.append([line[3:].strip(), []])
        else:
            groups[-1][1].append(line)
    return [(heading, lines) for heading, lines in groups if heading is not None or any(l.strip() for l in lines)]


def item_count(lines):
    """How many bullet items are in these lines."""
    return sum(1 for line in lines if line.startswith("- "))


def item_label(n):
    """'1 item', '2 items'."""
    return f"{n} item" if n == 1 else f"{n} items"


def tone_class(heading):
    """The colour family of a group, from its heading: new, improve, fixed, known, breaking or neutral."""
    h = (heading or "").lower()
    for prefix, tone in [("breaking", "breaking"), ("what's new", "new"), ("new", "new"),
                         ("improvement", "improve"), ("fixed", "fixed"), ("known", "known")]:
        if h.startswith(prefix):
            return tone
    return "neutral"


def lines_html(lines, linked):
    """The bullets and paragraphs of one group, as HTML. linked=False drops the ticket references."""
    out, in_list = [], False
    for line in lines:
        if line.startswith("- "):
            if not in_list:
                out.append('<ul class="items">')
                in_list = True
            out.append(f"  <li>{linkify(line[2:], linked)}</li>")
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        if line.strip():
            out.append(f"<p>{linkify(line, linked)}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def product_html(pid, md, live=False):
    """One product's items: a collapsed group for each heading, with its item count.
    Each group's id is '<pid>-<n>', where n is its position in the product (search_entries uses the same).

    With live=True, only items under LIVE_LINK_SECTIONS keep their ticket links."""
    parts = []
    for n, (heading, lines) in enumerate(section_groups(md)):
        inner = lines_html(lines, not live or heading in LIVE_LINK_SECTIONS)
        if heading is None:
            parts.append(inner)
            continue
        shown = HTML_HEADINGS.get(heading, heading)
        parts.append(
            f'<details class="group {tone_class(heading)}" id="{pid}-{n}">\n'
            f'<summary><h2>{html.escape(shown)}</h2><span class="chip">{item_count(lines)}</span></summary>\n'
            f'{inner}\n</details>'
        )
    return "\n".join(parts)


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


def slug(text):
    """A URL-safe id for a product section, e.g. 'Northwind ERP App v2.4' -> 'northwind-erp-app-v2-4'."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "section"


# Search within one page. It hides items that do not match, then the headings and product
# sections with nothing left to show. Matching sections open so the results are visible.
PAGE_SEARCH_SCRIPT = """
const pageSearch = document.getElementById('page-search');
const pageCount = document.getElementById('page-count');
pageSearch.addEventListener('input', () => {
  const words = pageSearch.value.trim().toLowerCase().split(/\\s+/).filter(Boolean);
  const searching = words.length > 0;
  document.querySelectorAll('li').forEach(li => {
    const text = li.textContent.toLowerCase();
    li.classList.toggle('hidden', searching && !words.every(w => text.includes(w)));
  });
  // Innermost first: a group is judged before the module that holds it. A block with no
  // matching item is hidden; while searching, the blocks with matches are opened.
  Array.from(document.querySelectorAll('details')).reverse().forEach(block => {
    const shown = block.querySelectorAll('li:not(.hidden)').length;
    block.classList.toggle('hidden', searching && shown === 0);
    if (searching && shown > 0) block.open = true;
  });
  const total = document.querySelectorAll('li:not(.hidden)').length;
  pageCount.textContent = searching ? total + (total === 1 ? ' match' : ' matches') : '';
});
"""
INCOMPLETE_JSON = ROOT / "outputs" / "incomplete-sentences.json"
# A finished sentence never ends on one of these words. A sentence that does was cut off.
DANGLING_ENDINGS = {
    "during", "while", "before", "after", "until", "without", "when", "where", "of", "the", "a", "an",
    "and", "or", "to", "with", "by", "from", "for", "on", "in", "at", "into", "if", "that", "which",
    "than", "as", "between", "across", "despite", "including", "among",
}
# Sentences the word rule cannot see, because they have no main verb. Found by the
# release-notes-updater check. Add a key here when the writer confirms another one.
NO_VERB_KEYS = {
    "KAN-46": "no main verb: the sentence is a noun phrase",
}
# A bullet on consolidreview.md: "- <sentence>. (C13, KAN-90). Action: ..."
REVIEW_LINE = re.compile(r"^- (.*) \((C\d+), (KAN-\d+)\)\. Action:")


def module_name(sample):
    """The module shown for a sample, for example 'Northwind Admin staff Module'."""
    product = json.loads((ROOT / "samples" / f"{sample}-changes.json").read_text(encoding="utf-8"))["product"]
    spec = importlib.util.spec_from_file_location("build_outputs", ROOT / "src" / "build-outputs.py")
    build = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(build)
    return build.display_product(product)


JIRA_CACHE = ROOT / "build-tmp" / "jira-cache.json"
# The writer's markers: the flagged sentence has been rephrased (rephrase=true), or the writer has
# approved it after the incomplete-sentence or grammar/spelling check (rnapproved=true). Set in the Jira description.
REPHRASE_MARKER = re.compile(r"\b(?:rephrase|rnapproved)\s*=\s*true\b", re.IGNORECASE)


def rephrased_keys():
    """Stories whose Jira description has rephrase=true or rnapproved=true (from the last full sync's cache)."""
    if not JIRA_CACHE.exists():
        return set()
    cache = json.loads(JIRA_CACHE.read_text(encoding="utf-8"))
    return {key for key, entry in cache.items() if REPHRASE_MARKER.search(entry.get("description") or "")}


GRAMMAR_FILE = ROOT / "build-tmp" / "grammar-check.json"


@functools.lru_cache(maxsize=None)
def grammar_module():
    """src/run-pipeline.py, loaded for its grammar_checks rules (capital, full stop, Action, spelling.csv)."""
    spec = importlib.util.spec_from_file_location("run_pipeline", ROOT / "src" / "run-pipeline.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def grammar_problems(line):
    """Short reasons for the grammar and spelling problems in one bullet, from the build's check."""
    return [fail.split(": ", 1)[0] for fail in grammar_module().grammar_checks(line)[1]]


def updater_grammar():
    """Grammar and spelling findings the release-notes-updater saved (step 6c): {key: [reason, ...]}."""
    if not GRAMMAR_FILE.exists():
        return {}
    return json.loads(GRAMMAR_FILE.read_text(encoding="utf-8"))


def incomplete_sentences(stem="consolidreview"):
    """Items in consolidated page `stem` (consolidreview or consolismefeedback) whose sentence is cut off
    or has no main verb, or that fail the grammar and spelling check, grouped by module. Items the writer
    marked rephrase=true are correct now, so they are left out."""
    md = (CONSOLI_MD / f"{stem}.md").read_text(encoding="utf-8")
    done = rephrased_keys()
    from_updater = updater_grammar()
    modules, sample = [], None
    for line in md.splitlines():
        heading = re.match(r"# (sample-\d+)\b", line)
        if heading:
            sample = heading.group(1)
            continue
        match = REVIEW_LINE.match(line)
        if not match or sample is None:
            continue
        text, change_id, key = match.groups()
        if key in done:
            continue
        reasons = []
        words = text.rstrip(".").split()
        last = words[-1].lower().strip(",;:") if words else ""
        if last in DANGLING_ENDINGS:
            reasons.append(f"cut off after '{last}'")
        if key in NO_VERB_KEYS:
            reasons.append(NO_VERB_KEYS[key])
        reasons += grammar_problems(line)
        reasons += from_updater.get(key, [])
        if not reasons:
            continue
        if not modules or modules[-1]["sample"] != sample:
            modules.append({"module": module_name(sample), "sample": sample, "items": []})
        modules[-1]["items"].append({
            "key": key, "change_id": change_id, "text": text, "reason": "; ".join(dict.fromkeys(reasons)),
        })
    return modules


SME_FINDINGS = ROOT / "smefeed" / "smefeedback.md"
FINDING_LINE = re.compile(r"^\d+\. \*\*(KAN-\d+)\*\*[^:]*:\s*(.*)$")


def smefeed_findings_into(modules):
    """Add the findings in smefeed/smefeedback.md (Incomplete Sentences and Grammar Checks) to the
    SME page's section, for each key that is on that page. The page's own text is kept; the finding
    is the reason. Returns the modules list, with the findings merged in."""
    if not SME_FINDINGS.exists():
        return modules
    on_page = {}
    sample = None
    for line in (CONSOLI_MD / "consolismefeedback.md").read_text(encoding="utf-8").splitlines():
        heading = re.match(r"# (sample-\d+)\b", line)
        if heading:
            sample = heading.group(1)
            continue
        match = REVIEW_LINE.match(line)
        if match and sample:
            text, change_id, key = match.groups()
            on_page[key] = (sample, change_id, text)
    section, label = None, None
    findings = []
    for line in SME_FINDINGS.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = re.sub(r'\s*\(\d+\)$', '', line[3:]).strip()
            label = {"Incomplete Sentences": "incomplete sentence", "Grammar Checks": "grammar or spelling"}.get(section)
            continue
        match = FINDING_LINE.match(line.strip())
        if match and label and match.group(1) in on_page:
            findings.append((match.group(1), label, match.group(2).strip()))
    for key, label, detail in findings:
        sample, change_id, text = on_page[key]
        reason = f"SME finding ({label}): {detail[:200]}"
        module = next((m for m in modules if m["sample"] == sample), None)
        if module is None:
            module = {"module": module_name(sample), "sample": sample, "items": []}
            modules.append(module)
        module["items"].append({"key": key, "change_id": change_id, "text": text, "reason": reason})
    modules.sort(key=lambda m: m["sample"])
    return modules


def incomplete_section(modules):
    """The review page section: every incomplete item, grouped by module."""
    if not modules:
        return ""
    total = sum(len(m["items"]) for m in modules)
    parts = [
        '<details id="incomplete-sentences" class="module">\n'
        '<summary><span class="mtitle">Incomplete Sentences and Grammar Checks</span>'
        f'<span class="chip big">{total}</span></summary>\n<div class="mbody">'
    ]
    for m in modules:
        parts.append(
            f'<details class="group neutral">\n<summary><h2>{html.escape(m["module"])}</h2>'
            f'<span class="chip">{len(m["items"])}</span></summary>\n<ul class="items">'
        )
        for item in m["items"]:
            parts.append(
                f"  <li>{linkify(item['text'])} ({ticket_link(item['key'])}, {html.escape(item['change_id'])}) "
                f"<em>{html.escape(item['reason'])}</em></li>"
            )
        parts.append("</ul>\n</details>")
    parts.append("</div>\n</details>")
    return "\n".join(parts)


def module_label(sample):
    """'Northwind Admin staff Module' -> 'Admin staff'."""
    return re.sub(r"^Northwind (.+?) Module$", r"\1", module_name(sample))


def format_date(iso):
    """'2026-12-02' -> '2 December 2026'."""
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {d:%B %Y}"


def release_info_html():
    """The opening block of the complete pages: the product version, the release date, the modules
    and their release dates. Module names and dates come from samples/sample-N-changes.json.
    The only version shown is PRODUCT_VERSION."""
    rows = []
    for path in sorted((ROOT / "samples").glob("sample-*-changes.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        sample = path.name[: -len("-changes.json")]
        rows.append((module_label(sample), data.get("date")))
    release_date = format_date(RELEASE_DATE)
    history = "\n".join(
        f"      <tr><td>{html.escape(label)}</td>"
        f"<td>{html.escape(format_date(iso) if iso else 'Not set in changes file')}</td></tr>"
        for label, iso in rows
    )
    return f"""<section class="release-info">
  <p class="intro">Welcome to Northwind ERP App Release Notes! This guide covers the latest features, enhancements, bug fixes, and known issues in this release.</p>
  <div class="stats">
    <div class="stat"><span class="label">Product version</span><span class="value"><b>{html.escape(PRODUCT_VERSION)}</b></span></div>
    <div class="stat"><span class="label">Release date</span><span class="value"><b>{html.escape(release_date)}</b></span></div>
    <div class="stat"><span class="label">Modules</span><span class="value"><b>{len(rows)}</b></span></div>
  </div>
  <h3>Release history</h3>
  <table>
    <thead><tr><th>Module</th><th>Release date</th></tr></thead>
    <tbody>
{history}
    </tbody>
  </table>
</section>"""


LIVE_FILE = "livecomplete.html"
LIVE_BUTTON =f'    <button onclick="window.open(\'{LIVE_FILE}\', \'_blank\')">Open {LIVE_FILE}</button>\n'


def render(md_path, live=False, extra=""):
    """Render one consolidated markdown file. live=True gives the live page (see product_html).
    extra is HTML added after the product sections."""
    md = md_path.read_text(encoding="utf-8")
    sections = split_sections(md)
    title = sections[0][0] if sections else md_path.stem
    # Every module is collapsed by default, and so is every item group inside it.
    if sections:
        content = "\n".join(
            f'<details class="module" id="{slug(name)}">\n'
            f'<summary><span class="mtitle">{html.escape(name)}</span>'
            f'<span class="chip big">{item_label(item_count(body.splitlines()))}</span></summary>\n'
            f'<div class="mbody">\n{product_html(slug(name), body, live)}\n</div>\n</details>'
            for name, body in sections
        )
    else:
        content = '<p class="empty">No completed changes.</p>'
    # The complete page (and its live copy, which renders the same file) opens with the release information.
    if md_path.stem == "consolidcomplete":
        content = f"{release_info_html()}\n{content}"
    if extra:
        content = f"{content}\n{extra}"
    status = STATUS_LABELS.get(md_path.stem)
    if md_path.stem == "consolidcomplete":
        status_line = f'  <div class="status version-badge"><b>Version {html.escape(PRODUCT_VERSION)}</b></div>\n'
    else:
        status_line = f'  <div class="status">{html.escape(status)}</div>\n' if status else ""
    # The complete page links to the live page. The live page does not link back.
    live_button = LIVE_BUTTON if md_path.stem == "consolidcomplete" and not live else ""
    # Every page except the live page has a Home button back to the entry page.
    home_button = "" if live else '    <button onclick="location.href=\'rnitems.html\'">Home</button>\n'
    page_search_script = PAGE_SEARCH_SCRIPT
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
    <input id="page-search" type="search" placeholder="Search this page" autocomplete="off">
    <span id="page-count" class="count"></span>
    <button onclick="setAll(true)">Expand all</button>
    <button onclick="setAll(false)">Collapse all</button>
{home_button}{live_button}  </div>
  <div class="card">
{content}
  </div>
  <footer>{html.escape(HEADER_TEXT)} release notes</footer>
</main>
<script>
function setAll(open) {{
  document.querySelectorAll('details').forEach(d => d.open = open);
}}
if (new URLSearchParams(location.search).has('print')) setAll(true);
// Opened from a search result: open the module and group that hold the item, and scroll to them.
if (location.hash) {{
  const target = document.getElementById(location.hash.slice(1));
  if (target) {{
    for (let el = target; el; el = el.parentElement) {{
      if (el.tagName === 'DETAILS') el.open = true;
    }}
    target.scrollIntoView();
  }}
}}
{page_search_script}</script>
</body>
</html>
"""


CONSOLIDATED_MD = ["consolidcomplete", "consolidreview", "consoliddraft", "consolismefeedback"]
# Status shown in bold under the header. Complete pages have no label.
STATUS_LABELS = {"consolidreview": "In Review", "consoliddraft": "In Draft", "consolismefeedback": "SMEFeedback"}


def main():
    p = argparse.ArgumentParser(description="Render the four consolidated markdown files as HTML. Per-sample HTML is not produced.")
    p.add_argument("--out", default=str(ROOT / "outputs" / "consolid_html"))
    args = p.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    # Per-sample HTML is no longer produced; remove any left from earlier runs.
    for stale in out.glob("sample-*-complete.html"):
        stale.unlink()
        print(f"Removed {stale}")

    # Incomplete sentences: a JSON worklist for the writer, and a section on the review page.
    modules = incomplete_sentences()
    sme_modules = smefeed_findings_into(incomplete_sentences("consolismefeedback"))
    INCOMPLETE_JSON.write_text(json.dumps({"modules": modules}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {INCOMPLETE_JSON} ({sum(len(m['items']) for m in modules)} items)")

    for stem in CONSOLIDATED_MD:
        source = CONSOLI_MD / f"{stem}.md"
        target = out / f"{stem}.html"
        if stem == "consolidreview":
            extra = incomplete_section(modules)
        elif stem == "consolismefeedback":
            extra = incomplete_section(sme_modules)
        else:
            extra = ""
        target.write_text(render(source, extra=extra), encoding="utf-8")
        print(f"Wrote {target}")

    live = out / LIVE_FILE
    live.write_text(render(CONSOLI_MD / "consolidcomplete.md", live=True), encoding="utf-8")
    print(f"Wrote {live}")

    items = out / "rnitems.html"
    items.write_text(render_index(), encoding="utf-8")
    print(f"Wrote {items}")


# Order of the square cards on rnitems.html: Draft, Review, SME Feedback, Complete.
CARD_ORDER = ["consoliddraft", "consolidreview", "consolismefeedback", "consolidcomplete"]

PAGE_CARDS = {
    "consolidcomplete": ("Complete", "Items finished and ready to publish.", "#2e7d32"),
    "consolidreview": ("In Review", "Items waiting for a writer's decision.", "#ef6c00"),
    "consoliddraft": ("In Draft", "Items in the draft, not started yet.", "#1565c0"),
    "consolismefeedback": ("SME Feedback", "Items for incorporating SME feedbacks.", "#6a1b9a"),
}


def search_entries():
    """One entry per bullet item on the four consolidated pages, for the index search box."""
    entries = []
    for stem in CONSOLIDATED_MD:
        md = (CONSOLI_MD / f"{stem}.md").read_text(encoding="utf-8")
        page_title, _, color = PAGE_CARDS[stem]
        for product, body in split_sections(md):
            for n, (heading, lines) in enumerate(section_groups(body)):
                # The anchor is the item's group on the page (see product_html), or the module if it has none.
                anchor = f"{slug(product)}-{n}" if heading is not None else slug(product)
                for line in lines:
                    if line.startswith("- "):
                        # The Jira keys are searchable but not shown. Complete items keep them only in a hidden tag.
                        keys = " ".join(sorted(set(TICKET_KEY.findall(line))))
                        entries.append({
                            "page": stem,
                            "pageTitle": page_title,
                            "color": color,
                            "product": product,
                            "section": HTML_HEADINGS.get(heading, heading) or "",
                            "anchor": anchor,
                            "text": JIRA_TAG.sub("", line[2:]).strip(),
                            "keys": keys,
                        })
    return entries


INDEX_STYLE = """
  * { box-sizing: border-box; }
  body {
    margin: 0; min-height: 100vh; display: flex; flex-direction: column; align-items: center;
    padding: 40px 20px; font-family: Segoe UI, Arial, sans-serif; color: #1d2433;
    background: radial-gradient(circle at top right, #dbe7ff, #f1f5fb 45%);
  }
  h1 {
    margin: 0 0 8px; font-size: 2.1em; letter-spacing: .01em;
    background: linear-gradient(90deg, #1e3a8a, #1d4ed8 60%, #3b82f6);
    -webkit-background-clip: text; background-clip: text; color: transparent;
  }
  p.sub { margin: 0 0 24px; color: #5b6478; text-transform: uppercase; letter-spacing: .12em; font-size: .8em; }
  .search { width: 100%; max-width: 760px; margin: 0 0 28px; }
  .search input {
    width: 100%; padding: 14px 18px; font: inherit; font-size: 1.05em;
    border: 1px solid #c9d2e3; border-radius: 12px; box-shadow: 0 2px 6px rgba(20,30,50,.06);
  }
  .search input:focus { outline: 2px solid #1565c0; border-color: transparent; }
  .grid {
    display: grid; grid-template-columns: repeat(2, 1fr); gap: 24px;
    width: 100%; max-width: 760px;
  }
  .card {
    position: relative; aspect-ratio: 1 / 1; display: flex; flex-direction: column;
    justify-content: space-between; padding: 28px; border-radius: 18px; background: #fff;
    text-decoration: none; color: inherit; overflow: hidden;
    box-shadow: 0 2px 6px rgba(20,30,50,.08), 0 10px 28px rgba(20,30,50,.08);
    border-top: 8px solid var(--accent);
    transition: transform .15s ease, box-shadow .15s ease;
  }
  .card:hover, .card:focus-visible {
    transform: translateY(-4px);
    box-shadow: 0 4px 10px rgba(20,30,50,.12), 0 18px 36px rgba(20,30,50,.14);
  }
  .label { font-size: 1.6em; font-weight: 700; color: var(--accent); }
  .desc { font-size: 1em; line-height: 1.5; color: #4a5268; }
  .open { font-weight: 600; color: var(--accent); }
  .results { width: 100%; max-width: 760px; }
  .results .count { color: #5b6478; margin: 0 0 12px; }
  .results ul { list-style: none; padding: 0; margin: 0; }
  .results li {
    background: #fff; border-left: 6px solid var(--accent); border-radius: 10px;
    padding: 14px 18px; margin-bottom: 12px; box-shadow: 0 2px 6px rgba(20,30,50,.06);
  }
  .results .meta { font-size: .85em; color: #5b6478; margin-bottom: 6px; }
  .results a { color: #1d2433; text-decoration: none; font-weight: 600; }
  .results a:hover { text-decoration: underline; }
  .hidden { display: none !important; }
  .update { width: 100%; max-width: 760px; margin: 0 0 24px; display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
  .update button {
    background: #1565c0; color: #fff; border: 0; border-radius: 8px;
    padding: 10px 18px; font: inherit; font-weight: 600; cursor: pointer;
  }
  .update button:hover { background: #0d47a1; }
  .update .note { color: #5b6478; font-size: .9em; }
  @media (max-width: 560px) {
    .grid { grid-template-columns: 1fr; }
    .card { aspect-ratio: auto; min-height: 180px; }
  }
  /* Bold only where the text has <b>. */
  body * { font-weight: 400 !important; }
  body b { font-weight: 700 !important; }
"""

# The command that refreshes Jira status and rebuilds every output. The page only copies it.
UPDATE_COMMAND = "bash src/update-outputs.sh"

INDEX_SCRIPT = """
const ENTRIES = __ENTRIES__;
const MAX_RESULTS = 100;
const input = document.getElementById('q');
const grid = document.getElementById('grid');
const results = document.getElementById('results');
const count = document.getElementById('count');
const list = document.getElementById('list');
const COMMAND = __COMMAND__;
const copyBtn = document.getElementById('copy');
const note = document.getElementById('copied');

copyBtn.addEventListener('click', async () => {
  let ok = false;
  try {
    await navigator.clipboard.writeText(COMMAND);
    ok = true;
  } catch (err) {
    // Fallback for browsers that block the clipboard API on local files.
    const area = document.createElement('textarea');
    area.value = COMMAND;
    document.body.appendChild(area);
    area.select();
    ok = document.execCommand('copy');
    area.remove();
  }
  note.textContent = ok
    ? 'Copied. Paste it into a terminal in the repo folder and press Enter.'
    : 'Copy failed. Run this in the repo folder: ' + COMMAND;
});

input.addEventListener('input', run);

function run() {
  const query = input.value.trim();
  const words = query.toLowerCase().split(/\\s+/).filter(Boolean);
  if (words.length === 0) {
    grid.classList.remove('hidden');
    results.classList.add('hidden');
    return;
  }
  const hits = ENTRIES.filter(e => {
    const haystack = (e.text + ' ' + e.keys + ' ' + e.product + ' ' + e.pageTitle).toLowerCase();
    return words.every(w => haystack.includes(w));
  });
  grid.classList.add('hidden');
  results.classList.remove('hidden');
  if (hits.length === 0) {
    count.textContent = 'No matches for "' + query + '".';
  } else {
    const shown = hits.length > MAX_RESULTS ? ' (showing first ' + MAX_RESULTS + ')' : '';
    count.textContent = hits.length + (hits.length === 1 ? ' match' : ' matches') + shown;
  }
  list.replaceChildren(...hits.slice(0, MAX_RESULTS).map(e => {
    const li = document.createElement('li');
    li.style.setProperty('--accent', e.color);
    const meta = document.createElement('div');
    meta.className = 'meta';
    meta.textContent = [e.pageTitle, e.product, e.section].filter(Boolean).join(' · ');
    const link = document.createElement('a');
    link.href = e.page + '.html#' + e.anchor;
    link.textContent = e.text;
    li.append(meta, link);
    return li;
  }));
}
"""


def release_info_style():
    """The CSS the release information block needs on the entry page: the colour variables and
    the .release-info rules from STYLE, so both pages show the block the same way."""
    root = re.search(r":root\s*\{[^}]*\}", STYLE).group(0)
    rules = [line for line in STYLE.splitlines() if ".release-info" in line]
    return "\n".join([root, *rules])


def render_index():
    """The entry page: the release information (as on livecomplete.html), a search box over every
    item, and one square card per consolidated page."""
    cards = "\n".join(
        f'    <a class="card" href="{stem}.html" style="--accent: {color}">\n'
        f'      <span class="label">{html.escape(title)}</span>\n'
        f'      <span class="desc">{html.escape(desc)}</span>\n'
        f'      <span class="open">Open &rarr;</span>\n'
        f'    </a>'
        for stem in CARD_ORDER
        for title, desc, color in [PAGE_CARDS[stem]]
    )
    # The data is plain JSON. "</" is escaped so the text cannot close the script tag early.
    entries_json = json.dumps(search_entries(), ensure_ascii=False).replace("</", "<\\/")
    script = INDEX_SCRIPT.replace("__ENTRIES__", entries_json).replace("__COMMAND__", json.dumps(UPDATE_COMMAND))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(HEADER_TEXT)} - Release Notes</title>
<style>{INDEX_STYLE}</style>
<style>{release_info_style()}</style>
</head>
<body>
<h1>{html.escape(HEADER_TEXT)} Release Notes</h1>
<p class="sub">Search all items, or choose a view</p>
<div class="search">
  <input id="q" type="search" placeholder="Search items, ticket keys (e.g. KAN-7), or products" autocomplete="off">
</div>
<div class="update">
  <button type="button" onclick="window.open('{LIVE_FILE}', '_blank')">Open {LIVE_FILE}</button>
  <button id="copy" type="button">Copy update command</button>
  <span id="copied" class="note"></span>
</div>
<div id="results" class="results hidden">
  <p id="count" class="count"></p>
  <ul id="list"></ul>
</div>
{release_info_html()}
<div id="grid" class="grid">
{cards}
</div>
<script>{script}</script>
</body>
</html>
"""


if __name__ == "__main__":
    main()
