#!/usr/bin/env bash
# Update every release-notes output in one command.
#
#   1. Runs the pipeline for the given change files (drafts and reviews).
#   2. Runs the release-notes-updater agent, which reads Jira status and
#      rebuilds the complete files, the in-progress and review sections,
#      consolidcomplete.md, and all HTML.
#
# Usage (from the repo root, in Git Bash):
#   bash src/update-outputs.sh                                  # all samples
#   bash src/update-outputs.sh samples/sample-1-changes.json    # some samples
set -euo pipefail

cd "$(dirname "$0")/.."

if [ "$#" -eq 0 ]; then
  set -- samples/*-changes.json
fi

for input in "$@"; do
  python src/run-pipeline.py --input "$input"
done

# Headless (-p) runs deny any tool that is not pre-approved, so the agent needs
# an explicit allowlist. Without it, the Jira lookup and file writes fail and
# the complete files are never refreshed.
# The prompt comes first: --allowedTools is variadic and would swallow it.
status=0
claude -p "Run your full procedure now for every sample listed in samples/jira-map.json, including sample-4 and sample-5. Rebuild the complete files, the review and in-progress sections, outputs/consolidcomplete.md, and all HTML." \
  --agent release-notes-updater \
  --allowedTools "Read,Write,Glob,Grep,mcp__atlassian__executeRead,Bash(python:*),Bash(date:*),Bash(rm:*),Bash(mkdir:*),Bash(cp:*)" \
  || status=$?

# Always rebuild the HTML and consolidcomplete.md, even if the agent failed.
python src/render-html.py

if [ "$status" -ne 0 ]; then
  echo "WARNING: release-notes-updater exited with status $status. Complete files may be stale." >&2
  exit "$status"
fi
