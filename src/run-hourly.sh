#!/usr/bin/env bash
# Jira sync and rebuild, run every 20 minutes by the Windows scheduled task "ReleaseNotesHourlySync".
# The run reads Jira only: it writes build-tmp/jira-state.json, then rebuilds the outputs. It never creates tickets.
# A run is skipped while the previous one is still going. A run that is more than 15 minutes long is stopped.
# Output is appended to logs/hourly-update.log.
set -uo pipefail

cd "$(dirname "$0")/.."
mkdir -p logs
LOG=logs/hourly-update.log
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

# One run at a time. A lock older than 60 minutes is left by a stopped run.
LOCK=logs/hourly.lock
if ! mkdir "$LOCK" 2>/dev/null; then
  if [ -n "$(find "$LOCK" -maxdepth 0 -mmin +60 2>/dev/null)" ]; then
    rm -rf "$LOCK"; mkdir "$LOCK"
  else
    echo "=== $(stamp) skipped: the previous run is still going ===" >> "$LOG"
    exit 0
  fi
fi
trap 'rm -rf "$LOCK"' EXIT

# The scheduler's PATH may not include the claude command, so fall back to the npm install.
CL="${CLAUDE_BIN:-claude}"
if ! command -v "$CL" >/dev/null 2>&1; then
  CL="$(cygpath -u "$APPDATA")/npm/node_modules/@anthropic-ai/claude-code/bin/claude.exe"
fi

echo "=== $(stamp) start ===" >> "$LOG"

# The hourly run reads only. Its tool list is the sync agent's frontmatter list, filtered to read-only tools.
AGENT_FILE="plugins/release-notes/agents/release-notes-updater.md"
HOURLY_TOOLS=$(python -I -c "import re,sys; allow={'Read','Write','Glob','Grep','mcp__atlassian__executeRead','Bash(date:*)','Bash(mkdir:*)'}; t=open(sys.argv[1],encoding='utf-8').read(); m=re.search(r'^tools:\s*(.*)$', t, re.M); items=[x.strip() for x in (m.group(1) if m else '').split(',')]; print(','.join(x for x in items if x in allow))" "$AGENT_FILE")
if [ -z "$HOURLY_TOOLS" ]; then
  echo "=== $(stamp) end: no read-only tools found in $AGENT_FILE ===" >> "$LOG"
  exit 2
fi

timeout 900 "$CL" -p "Run the Jira sync procedure now. Create missing tickets: no. Write build-tmp/jira-state.json and stop. Do not write any other file." \
  --agent release-notes:release-notes-updater \
  --allowedTools "$HOURLY_TOOLS" \
  < /dev/null >> "$LOG" 2>&1
status=$?
if [ "$status" -eq 124 ]; then
  echo "WARNING: the sync was stopped after 15 minutes." >> "$LOG"
fi
python src/build-outputs.py >> "$LOG" 2>&1 || status=$?
python src/render-html.py >> "$LOG" 2>&1 || status=$?
echo "=== $(stamp) end (exit $status) ===" >> "$LOG"
exit "$status"
