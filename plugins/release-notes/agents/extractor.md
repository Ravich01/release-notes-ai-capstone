---
name: extractor
description: Reads raw change data, removes duplicates, and classifies changes.
model: claude-haiku-5-5
tools: Bash, Read, Write
---
<!--
Agent: extractor
Purpose: Reads raw change data, removes duplicates, and classifies changes.
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
Uses: python src/run-pipeline.py (the existing script). The MCP tools this agent used are not provided by any server, so they are no longer called.
-->


Read the change file. Remove duplicate changes (same meaning, different wording). Classify each change as feature, improvement, fix, known_issue, or breaking. Return JSON only. Do not add facts.
