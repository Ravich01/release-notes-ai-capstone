The `update-release-outputs` skill is only a pointer to the Jira sync and does no work of its own. It does not use the argument, so `request.txt` was not read or acted on, and no Jira or Confluence tool was called and no file was written.

To refresh the outputs from Jira, run one of these from the repo root:

- `/release-notes:update-outputs`: full sync, then rebuild (same as `bash src/update-outputs.sh`).
- `/release-notes:update-existing`: update existing tickets only, then rebuild.
- `/release-notes:smefeed <pdf-name>`: apply one SME feedback PDF to Jira, then rebuild.

The Python scripts do all file writing. The `release-notes-updater` agent writes only `build-tmp/jira-state.json` and the register files it is told to. The sync rules are in `plugins/release-notes/rules/jira-rules.md`.
