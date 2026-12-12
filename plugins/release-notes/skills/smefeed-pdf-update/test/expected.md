**Test mode result for `test/input.txt`** (no Jira or Confluence calls, no files written)

**Items parsed (1):**

| Key | Summary | Audience | Action |
|---|---|---|---|
| KAN-9 | Faster sign in on slow networks | Mobile users | None |

**Step 2a, RAG match: not run.** The skill calls `python src/build-rag-index.py --query`, but that script does not exist in this repo, so no match was recorded. The skill's example match of 0.626 for this sentence came from a different setup and isn't confirmed here.

**What the Jira step would do:** the skill can't decide this without KAN-9's current description, which test mode doesn't read.
- If KAN-9's Summary, Audience or Action differs from the values above, the skill would update its description (keeping its Source and Type lines), then move it to SMEFeedback (transition 21).
- If they match, KAN-9 would be left unchanged and not moved.

**Other notes:**
- Step 1 (skip if already processed) was not applied, since the fixture is a `.txt` file, not a PDF, and it has no entry in `smefeed/processed-pdfs.json`.
- No `[KAN-n]` item lacks a tag, so nothing is reported as unused.
