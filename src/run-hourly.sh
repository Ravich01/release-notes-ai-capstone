#!/usr/bin/env bash
# Run the Jira sync once, then rebuild the outputs. Used by the hourly scheduled task.
# The hourly run never creates Jira tickets; only update-outputs.sh does.
# Output is appended to logs/hourly-update.log.
set -uo pipefail

cd "$(dirname "$0")/.."
mkdir -p logs

echo "=== $(date -u +%Y-%m-%dT%H:%M:%SZ) start ===" >> logs/hourly-update.log
claude -p "Run the Jira sync procedure now. Create missing tickets: no. Write build-tmp/jira-state.json and stop. Do not write any other file." \
  --agent release-notes:release-notes-updater \
  --allowedTools "Read,Write,Glob,Grep,mcp__atlassian__executeRead,Bash(date:*),Bash(mkdir:*)" \
  >> logs/hourly-update.log 2>&1
status=$?
python src/build-outputs.py >> logs/hourly-update.log 2>&1 || status=$?
python src/render-html.py >> logs/hourly-update.log 2>&1 || status=$?
echo "=== $(date -u +%Y-%m-%dT%H:%M:%SZ) end (exit $status) ===" >> logs/hourly-update.log
exit "$status"
