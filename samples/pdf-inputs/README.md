# PDF inputs

Put release-notes PDFs here. The release-notes-updater agent reads each PDF with the Read tool (page by page), finds the release-note items in it, and writes them as text to `samples/rag/<pdf-name>.md`.

Each item must give, as the inputbase does: a heading or sentence, a module (Admin staff, Retail, Finance, Supply Chain, or Customer Support), a category (What's New, Enhancements, Bug Fixes, or Known Issues), and an audience if the PDF gives one. An item without a module is reported and not written.

Rules are in `plugins/release-notes/skills/inputbase-intake/SKILL.md`, section 7.
