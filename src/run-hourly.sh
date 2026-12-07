#!/usr/bin/env bash
# Run the release-notes-updater agent once. Used by the hourly scheduled task.
# Updates outputs/*.md, samples/jira-map.json, and the HTML files.
# Output is appended to logs/hourly-update.log.
set -uo pipefail

cd "$(dirname "$0")/.."
mkdir -p logs

echo "=== $(date -u +%Y-%m-%dT%H:%M:%SZ) start ===" >> logs/hourly-update.log
claude -p "Run your full procedure now for every sample listed in samples/jira-map.json. Update samples/jira-map.json, rebuild every outputs/*-complete.md, outputs/*-draft.md, outputs/*-review.md, outputs/*-inprogress.md, outputs/consolidcomplete.md, and all HTML in outputs/html/. Do not commit anything." \
  --agent release-notes-updater \
  --allowedTools "Read,Write,Glob,Grep,mcp__atlassian__executeRead,Bash(python:*),Bash(date:*),Bash(rm:*)" \
  >> logs/hourly-update.log 2>&1
status=$?
echo "=== $(date -u +%Y-%m-%dT%H:%M:%SZ) end (exit $status) ===" >> logs/hourly-update.log
exit "$status"
