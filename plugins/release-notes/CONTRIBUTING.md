# Contributing to the release-notes plugin

1. Change a skill or agent in its own folder. Keep the header comment at the top of the file up to date.
2. Bump the plugin version in `.claude-plugin/plugin.json` for any change to a rule, an output format, a tool name or a path. Add a line to `CHANGELOG.md`.
3. Record any breaking change (a renamed agent, a moved file, a changed output) in `CHANGELOG.md`, and update every command or script that uses it.
4. Score a changed skill or agent against `peer-review-rubric.md` before merging, and record the date in its header.
5. Do not put a model name in the instructions. The tested model goes in the header; the model setting goes in the agent's frontmatter only.
6. Put every Jira rule in `rules/jira-rules.md`. Other files refer to it and do not copy it.
7. Review every skill and agent each quarter. The next review is due 2027-03-12, and each header states its next review date.
