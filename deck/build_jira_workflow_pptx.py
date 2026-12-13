"""Builds deck/jira-workflow-9-slides.pptx (6 slides, 16:9).

Run from the repo root:  python deck/build_jira_workflow_pptx.py
Requires: python-pptx
"""
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

OUT = Path(__file__).resolve().parent / "jira-workflow-9-slides.pptx"

NAVY = RGBColor(0x1F, 0x2A, 0x44)
TEAL = RGBColor(0x0E, 0x7C, 0x86)
GREY = RGBColor(0x4A, 0x4F, 0x5C)
LIGHT = RGBColor(0xEE, 0xF4, 0xF5)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
AMBER = RGBColor(0xB5, 0x6A, 0x00)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def add_text(slide, x, y, w, h, paras, fill=None, line=None, anchor=MSO_ANCHOR.TOP,
             shape=MSO_SHAPE.RECTANGLE, margin=0.15):
    """paras: list of (text, size_pt, bold, color[, align])."""
    if fill is None and line is None:
        shp = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    else:
        shp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
        if fill is not None:
            shp.fill.solid()
            shp.fill.fore_color.rgb = fill
        else:
            shp.fill.background()
        if line is None:
            shp.line.fill.background()
        else:
            shp.line.color.rgb = line
            shp.line.width = Pt(1.25)
        shp.shadow.inherit = False
    tf = shp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, Inches(margin))
    for i, p in enumerate(paras):
        text, size, bold, color = p[:4]
        align = p[4] if len(p) > 4 else PP_ALIGN.LEFT
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        para.space_after = Pt(5)
        run = para.add_run()
        run.text = text
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
        run.font.name = "Calibri"
    return shp


def header(slide, title, kicker):
    add_text(slide, 0.6, 0.35, 12.1, 0.4, [(kicker.upper(), 13, True, TEAL)])
    add_text(slide, 0.6, 0.7, 12.1, 0.9, [(title, 30, True, NAVY)])
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.55),
                                 Inches(12.1), Inches(0.04))
    bar.fill.solid()
    bar.fill.fore_color.rgb = TEAL
    bar.line.fill.background()


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def bullets(items, size=15, color=GREY):
    return [("•  " + t, size, False, color) for t in items]


# ---------- Slide 1: title ----------
s = prs.slides.add_slide(BLANK)
bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
bg.fill.solid()
bg.fill.fore_color.rgb = NAVY
bg.line.fill.background()
add_text(s, 0.9, 2.0, 11.5, 1.0, [("Release Notes: Jira Ticket Workflow", 40, True, WHITE)])
add_text(s, 0.9, 3.0, 11.5, 0.8,
         [("How tickets are created, moved from Draft and Review to Completed, "
           "and updated with SME feedback", 20, False, RGBColor(0xC9, 0xE4, 0xE7))])
add_text(s, 0.9, 4.4, 11.5, 0.6,
         [("Project KAN  •  Release 26.12  •  Synthetic 'Northwind' data",
           15, False, RGBColor(0xC9, 0xE4, 0xE7))])
notes(s, "Three parts: creating tickets from PDF, Confluence and Markdown; moving tickets "
         "through the statuses; and applying SME feedback from a PDF, Confluence or by hand.")

# ---------- Slide 2: creation ----------
s = prs.slides.add_slide(BLANK)
header(s, "Creating Jira tickets from PDF, Confluence and Markdown", "1 · Creation")
cols = [
    ("PDF", [
        "Place the file in samples/pdf-inputs/.",
        "The updater reads it page by page and writes rag/<name>.md, copying the text as written.",
        "Each item then goes through the same intake rules as Markdown.",
    ]),
    ("Confluence", [
        "Release-note items page 1310956 (“2612rnitems”, space ReleaseNot).",
        "Module headings give the sample; sections map to categories (What's New → New feature, Bug Fixes → Fixed issue).",
        "Audience and Action come from the parentheses on each item.",
    ]),
    ("Markdown", [
        "Write items in samples/inputbase as Heading: blocks, or as ## section and ### Title - module entries.",
        "Each block can set Category Type, Audience, Module and Status.",
        "src/ingest-inputbase.py reads the file and applies the intake rules.",
    ]),
]
for i, (name, items) in enumerate(cols):
    x = 0.6 + i * 4.1
    add_text(s, x, 1.85, 3.9, 0.6, [(name, 19, True, WHITE)], fill=TEAL,
             anchor=MSO_ANCHOR.MIDDLE, margin=0.2)
    add_text(s, x, 2.45, 3.9, 3.05, bullets(items, 14), fill=LIGHT, margin=0.2)
add_text(s, 0.6, 5.75, 12.1, 1.2, [
    ("Rules applied to every item", 15, True, NAVY),
    ("Module → sample and epic (KAN-4, 5, 6, 34, 36)  •  labels 26.12-Release-Notes plus the module  •  "
     "a heading that duplicates an existing Story is never created again  •  "
     "an unmatched or invalid item is reported, not guessed.", 14, False, GREY),
])
notes(s, "Unmatched modules and invalid category values are reported and left out, so nothing "
         "is invented. A heading that already exists in KAN is mapped to the existing Story.")

# ---------- Slide 3: status flow ----------
s = prs.slides.add_slide(BLANK)
header(s, "Ticket status flow: Draft and Review to Completed", "2 · Status")
stages = [("Draft / To Do", "New item, not yet confirmed", NAVY),
          ("Review", "Writer confirms category and wording", TEAL),
          ("SMEFeedback", "SME changed the wording or commented", AMBER),
          ("Completed", "Writer adds smenote=true", RGBColor(0x2E, 0x7D, 0x32))]
bw, gap, y0 = 2.6, 0.9, 2.1
for i, (name, sub, col) in enumerate(stages):
    x = 0.6 + i * (bw + gap)
    add_text(s, x, y0, bw, 1.0, [(name, 18, True, WHITE, PP_ALIGN.CENTER)], fill=col,
             anchor=MSO_ANCHOR.MIDDLE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x, y0 + 1.1, bw, 0.9, [(sub, 13, False, GREY, PP_ALIGN.CENTER)])
    if i < len(stages) - 1:
        arr = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + bw + 0.12), Inches(y0 + 0.35),
                                 Inches(gap - 0.24), Inches(0.3))
        arr.fill.solid()
        arr.fill.fore_color.rgb = GREY
        arr.line.fill.background()
add_text(s, 0.6, 4.25, 12.1, 2.7, [
    ("When each move happens", 16, True, NAVY),
    ("Draft → Review: automatic, when a Draft ticket is 3 days old or 5 days or less from its due date (sync check).", 14, False, GREY),
    ("Created as Review: incomplete items and High-priority items, whatever their status line says.", 14, False, GREY),
    ("Review → SMEFeedback: only when an SME's PDF, Confluence page or manual edit changes the ticket's wording, or an SME comments on it.", 14, False, GREY),
    ("SMEFeedback → Completed: only on the writer's marker smenote=true, in any case. Nothing else moves a ticket to Completed.", 14, False, GREY),
    ("A ticket in SMEFeedback or Completed never goes back to Review through an SME update.", 14, False, GREY),
])
notes(s, "A status set by a full Jira sync is final. Only changed items go to SMEFeedback; "
         "unchanged items keep their status.")

# ---------- Slide 4: how the updates are made ----------
s = prs.slides.add_slide(BLANK)
header(s, "How tickets are updated from Draft and Review to Completed", "2 · Status, in practice")
rows = [
    ("Step", "What happens", "Jira transition"),
    ("Sync run", "release-notes-updater reads each Story and epic child, and applies the rules when Apply fixes: yes is set", "none"),
    ("Draft → Review", "Automatic when the ticket is 3 days old or due in 5 days or less", "looked up at run time"),
    ("Due dates", "Standard priority: 21 Dec 2026. High priority: 18 Dec 2026. No date may be later than 21 Dec 2026", "none"),
    ("Review → SMEFeedback", "After an SME change: the description is edited first, then the ticket moves", "21"),
    ("To Do → SMEFeedback", "Goes through Review first, then SMEFeedback", "51, then 21"),
    ("SMEFeedback → Completed", "Writer adds smenote=true to a comment or description", "41"),
]
tbl = s.shapes.add_table(len(rows), 3, Inches(0.6), Inches(1.9), Inches(12.1), Inches(3.6)).table
tbl.columns[0].width = Inches(3.0)
tbl.columns[1].width = Inches(7.3)
tbl.columns[2].width = Inches(1.8)
for r, row in enumerate(rows):
    for c, val in enumerate(row):
        cell = tbl.cell(r, c)
        cell.text = val
        cell.margin_left = cell.margin_right = Inches(0.1)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        para = cell.text_frame.paragraphs[0]
        para.runs[0].font.size = Pt(14 if r else 15)
        para.runs[0].font.bold = (r == 0) or c == 0
        para.runs[0].font.name = "Calibri"
        para.runs[0].font.color.rgb = WHITE if r == 0 else GREY
        cell.fill.solid()
        cell.fill.fore_color.rgb = TEAL if r == 0 else (LIGHT if r % 2 else WHITE)
add_text(s, 0.6, 5.85, 12.1, 1.0, [
    ("Commands: bash src/update-outputs.sh (full sync and rebuild), or /release-notes:update-outputs in Claude Code. "
     "Writers confirm categories in Review; the sync never sets a status by guesswork.", 14, False, GREY)])
notes(s, "Transition IDs are the ones the skills use: 51 = Review, 21 = SMEFeedback, 41 = Completed.")

# ---------- Slide 5: SME feedback ----------
s = prs.slides.add_slide(BLANK)
header(s, "Incorporating SME feedback: PDF, Confluence or manually in Jira", "3 · SME feedback")
cols = [
    ("From a PDF", [
        "Save it as smefeed/<name>.pdf.",
        "Each [KAN-n] item gives the Summary, Audience and Action.",
        "smefeed-pdf-update compares each item with its local record and reads Jira only where it differs.",
        "Changed tickets are updated and moved to SMEFeedback. Unchanged ones are left alone.",
    ]),
    ("From Confluence", [
        "A comment on the SME review page, such as 'Comment for KAN-186', with an 'Updated Release Note'.",
        "smefeed-confluence-comments sets the ticket's Summary line and moves it to SMEFeedback.",
        "A 'Review Note' is a question for the writer. It is not applied.",
    ]),
    ("Manually in Jira", [
        "Edit the Summary line in the ticket description. Keep the Source and Type lines.",
        "Move the ticket to SMEFeedback.",
        "Record the SME's words with smecomment: so the writer sees them.",
        "Grammar findings go to smefeed/smefeedback.md. Jira text is not changed for them.",
    ]),
]
for i, (name, items) in enumerate(cols):
    x = 0.6 + i * 4.1
    add_text(s, x, 1.85, 3.9, 0.6, [(name, 19, True, WHITE)], fill=AMBER,
             anchor=MSO_ANCHOR.MIDDLE, margin=0.2)
    add_text(s, x, 2.45, 3.9, 4.2, bullets(items, 14), fill=LIGHT, margin=0.2)
notes(s, "Each PDF is applied once; processed PDFs are recorded in smefeed/processed-pdfs.json. "
         "The three routes give the same result: the description is updated and the ticket moves to SMEFeedback.")

# ---------- Slide 6: safeguards ----------
s = prs.slides.add_slide(BLANK)
header(s, "Review guidelines for writers", "3 · Review")
items = [
    "Why a Story is in Review: an incomplete item (no Category Type, no full stop, no Audience, Module or Action), a High-priority item, a category the sync could not decide, or a Draft near its due date.",
    "Category: confirm one of New feature, Dropped feature, Improvement, Known issue or Fixed issue. Record it as rnfinal=<category> in a comment or the description. The newest marker wins.",
    "Wording: one complete sentence ending in a full stop. Use approved terms (terminology-guard), match examples/good.md, and avoid examples/bad.md. No ticket IDs or internal URLs.",
    "Audience and action: the audience in parentheses names who is affected. The action line says what the user does, or None.",
    "Facts: every claim must trace to the input item. Do not add new facts. Spelling findings are reported, not changed by agents.",
    "Only the writer adds rnfinal= or smenote=true. Agents never write these markers.",
    "Scoring: Draft, Review and SMEFeedback tickets are compared with good.md and bad.md and get no Quality Score. Other tickets are scored on the 10-point checklist.",
]
add_text(s, 0.6, 1.85, 12.1, 4.75, bullets(items, 15), fill=LIGHT, margin=0.3)
add_text(s, 0.6, 6.7, 12.1, 0.5, [("Source: plugins/release-notes/skills/release-notes-checklist, review-register, "
                                   "release-notes-style and terminology-guard.", 12, False, GREY)])
notes(s, "A Story leaves Review only when the writer records rnfinal=, or when an SME update moves it to SMEFeedback. "
         "Completed comes only from smenote=true on a SMEFeedback ticket. Synthetic data only.")

# ---------- Slide 7 (built here, placed at position 5): safeguards ----------
s = prs.slides.add_slide(BLANK)
header(s, "Safeguards that keep the Jira workflow safe", "Summary")
items = [
    "Only tickets whose wording changed move to SMEFeedback, whatever their status.",
    "SME updates never create or delete a ticket, and never change the Source or Type lines.",
    "SMEFeedback and Completed tickets never go back to Review through an SME update.",
    "Completed happens only on the writer's smenote=true marker.",
    "Duplicate headings are never created; the existing Story is used and reported.",
    "Spelling and grammar issues are reported, not moved to Review. Incomplete sentences go to Review at High priority.",
    "A status set by a full sync is final, and every due date is no later than 21 Dec 2026.",
]
add_text(s, 0.6, 1.9, 12.1, 4.6, bullets(items, 17), fill=LIGHT, margin=0.3)
add_text(s, 0.6, 6.65, 12.1, 0.5, [("Source: plugins/release-notes/rules/jira-rules.md and the skills named in each slide.",
                                    12, False, GREY)])
notes(s, "Rules are in plugins/release-notes/rules/jira-rules.md. Synthetic data only.")

# ---------- Slide: Northwind ERP App and its modules ----------
s = prs.slides.add_slide(BLANK)
header(s, "Northwind ERP App and its five modules", "Product")
add_text(s, 0.6, 1.8, 12.1, 0.5, [
    ("Release 26.12  •  Release date 28 December 2026  •  Document version 1.0", 16, True, TEAL)])


def add_table(slide, rows, widths, top, row_h=0.5):
    shape = slide.shapes.add_table(len(rows), len(widths), Inches(0.6), Inches(top),
                                   Inches(sum(widths)), Inches(row_h * len(rows)))
    tbl = shape.table
    for c, w in enumerate(widths):
        tbl.columns[c].width = Inches(w)
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            cell = tbl.cell(r, c)
            cell.text = val
            cell.margin_left = cell.margin_right = Inches(0.1)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            run = cell.text_frame.paragraphs[0].runs[0]
            run.font.size = Pt(14 if r else 15)
            run.font.bold = (r == 0) or c == 0
            run.font.name = "Calibri"
            run.font.color.rgb = WHITE if r == 0 else GREY
            cell.fill.solid()
            cell.fill.fore_color.rgb = TEAL if r == 0 else (LIGHT if r % 2 else WHITE)
    return tbl


add_table(s, [
    ("Module", "Sample", "Product in the changes file", "Jira epic", "Version"),
    ("Admin staff", "sample-1", "Northwind Admin staff App", "KAN-4", "2.4"),
    ("Retail", "sample-2", "Northwind Retail App", "KAN-5", "2.5"),
    ("Finance", "sample-3", "Northwind Finance App", "KAN-6", "8.3.0"),
    ("Customer Support", "sample-4", "Northwind ERP App - Customer Support", "KAN-34", "8.3.0"),
    ("Supply Chain", "sample-5", "Northwind ERP App - Supply Chain Support", "KAN-36", "8.3.0"),
], [2.6, 1.6, 4.6, 1.8, 1.5], top=2.45)
add_text(s, 0.6, 5.5, 12.1, 1.5, bullets([
    "Each Jira ticket belongs to one module epic. A Story or Task with no epic is in Draft, listed under “Without Epics” with its status, and moves to Review automatically or manually.",
    "Outputs: one page per view (Complete, Review, Draft, SME Feedback), a live Complete page, and an entry page with search.",
], 15))
notes(s, "Five modules, one sample each. Release date and document version are set in src/render-html.py "
         "(RELEASE_DATE, DOC_VERSION) and appear on the complete pages.")

# ---------- Slide: references ----------
s = prs.slides.add_slide(BLANK)
header(s, "Reference documents in the repo", "Where to look for more")
add_table(s, [
    ("File", "What it covers"),
    ("README.md", "Project purpose, setup, how to run the pipeline, and how to update all outputs"),
    ("docs/user-guide.md", "Full guide (sections 1 to 11): running the app, adding items, writer actions, reading the outputs, Jira rules, SME feedback, troubleshooting"),
    ("handycommands", "Ready-to-copy commands: update, add Confluence or PDF items, apply SME feedback, run the tests"),
], [3.2, 8.9], top=2.0, row_h=0.8)
add_text(s, 0.6, 5.5, 12.1, 1.2, bullets([
    "Also in the repo: plugins/release-notes/rules/jira-rules.md (the Jira rules) and docs/glossary.md (status names).",
], 15))
notes(s, "Point reviewers to the user guide for the full process, README.md for setup, and handycommands for the commands.")

# Final order: 1 title, 2 Northwind modules, 3 creation, 4 status flow, 5 status in practice,
# 6 safeguards, 7 review guidelines, 8 SME feedback, 9 references.
ids = prs.slides._sldIdLst
slides = list(ids)
# build order: 0 title,1 creation,2 status,3 practice,4 SME,5 review,6 safeguards,7 modules,8 references
new_order = [slides[0], slides[7], slides[1], slides[2], slides[3], slides[6], slides[5], slides[4], slides[8]]
for el in slides:
    ids.remove(el)
for el in new_order:
    ids.append(el)

prs.save(OUT)
print(f"Saved {OUT}")
