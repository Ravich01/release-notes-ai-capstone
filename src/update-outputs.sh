#!/usr/bin/env bash
# Update every release-notes output in one command.
#
#   0. Runs src/ingest-inputbase.py. It adds every item in samples/inputbase
#      that is not yet in a sample's changes file, with its status and whether
#      it is incomplete. A changed heading is reported, not added.
#   1. Runs the release-notes-updater agent with "Create missing tickets: yes"
#      and "Apply fixes: yes", so every check in the agent runs and its Jira
#      changes are made on every run. It creates a Story for every change that
#      has none, applies the skills.md rules, and writes build-tmp/jira-state.json
#      and samples/review-register.json where its rules say so.
#   2. Runs src/build-outputs.py. This applies the Jira state to
#      samples/jira-map.json and the changes files, then rebuilds every
#      output markdown file under outputs/.
#   3. Runs src/render-html.py. This writes the four consolidated HTML files.
#
# Usage (from the repo root, in Git Bash):
#   bash src/update-outputs.sh
#
# Step 2 and 3 always run, even if the agent fails. If the agent fails, the
# build uses the statuses already stored in samples/jira-map.json.
set -uo pipefail

cd "$(dirname "$0")/.."

# Headless (-p) runs deny any tool that is not pre-approved, so the agent needs
# an explicit allowlist. The prompt comes first: --allowedTools is variadic and
# would swallow it.
status=0
python src/ingest-inputbase.py || echo "WARNING: samples/inputbase has items that were not added. See the CHANGED or SKIP lines above." >&2

claude -p "Run the Jira sync procedure now, with every check. Create missing tickets: yes. Apply fixes: yes. Write build-tmp/jira-state.json, build-tmp/jira-cache.json, samples/review-register.json, and samples/<sample>-changes.json (for the full-stop fix, step 3f) where the rules say so. Write no other file." \
  --agent release-notes-updater \
  --allowedTools "Read,Write,Edit,Glob,Grep,Skill,mcp__atlassian__executeRead,mcp__atlassian__executeWrite,mcp__atlassian__listJiraIssueComments,mcp__atlassian__transitionJiraIssue,mcp__atlassian__editJiraIssue,Bash(date:*),Bash(mkdir:*)" \
  || status=$?

python src/build-outputs.py --log logs/manual-update-outputs.log || exit 1
python src/render-html.py || exit 1

if [ "$status" -ne 0 ]; then
  echo "WARNING: release-notes-updater exited with status $status. Outputs were rebuilt from the last known Jira state." >&2
  exit "$status"
fi
