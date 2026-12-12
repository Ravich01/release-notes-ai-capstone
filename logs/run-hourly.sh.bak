#!/usr/bin/env bash
# Run the Jira sync once, then rebuild the outputs. Used by the hourly scheduled task.
# The hourly run never creates Jira tickets; only update-outputs.sh does.
# Output is appended to logs/hourly-update.log.
set -uo pipefail

cd "$(dirname "$0")/.."
mkdir -p logs

echo "=== $(date -u +%Y-%m-%dT%H:%M:%SZ) start ===" >> logs/hourly-update.log
# The hourly run reads only. Its tool list is the agent's frontmatter list (plugins/release-notes/agents/release-notes-updater.md)
# filtered to the read-only tools, so there is still one list to edit.
AGENT_FILE="plugins/release-notes/agents/release-notes-updater.md"
HOURLY_TOOLS=$(python -I -c "import re,sys; allow={'Read','Write','Glob','Grep','mcp__atlassian__executeRead','Bash(date:*)','Bash(mkdir:*)'}; t=open(sys.argv[1],encoding='utf-8').read(); m=re.search(r'^tools:\s*(.*)$', t, re.M); items=[x.strip() for x in (m.group(1) if m else '').split(',')]; print(','.join(x for x in items if x in allow))" "$AGENT_FILE")
[ -n "$HOURLY_TOOLS" ] || { echo "No read-only tools found in $AGENT_FILE. Nothing was run." >> logs/hourly-update.log; exit 2; }
claude -p "Run the Jira sync procedure now. Create missing tickets: no. Write build-tmp/jira-state.json and stop. Do not write any other file." \
  --agent release-notes:release-notes-updater \
  --allowedTools "$HOURLY_TOOLS" \
  >> logs/hourly-update.log 2>&1
status=$?
python src/build-outputs.py >> logs/hourly-update.log 2>&1 || status=$?
python src/render-html.py >> logs/hourly-update.log 2>&1 || status=$?
echo "=== $(date -u +%Y-%m-%dT%H:%M:%SZ) end (exit $status) ===" >> logs/hourly-update.log
exit "$status"
