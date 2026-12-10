#!/usr/bin/env bash
# Regenerate only the consolidated HTML pages from the existing outputs/*.md files,
# then open the entry page (rnitems.html) in Google Chrome.
# No Jira calls, and no markdown is rebuilt.
#
# Usage (from the repo root, in Git Bash):
#   bash src/update-html.sh
set -euo pipefail

cd "$(dirname "$0")/.."

python src/render-html.py

# Find Chrome. Passing several file URLs to a running Chrome opens them as tabs
# in that window. If Chrome is not running, it starts with those tabs.
CHROME=""
for candidate in \
  "/c/Program Files/Google/Chrome/Application/chrome.exe" \
  "/c/Program Files (x86)/Google/Chrome/Application/chrome.exe"; do
  if [ -x "$candidate" ]; then
    CHROME="$candidate"
    break
  fi
done

if [ -z "$CHROME" ]; then
  echo "WARNING: Google Chrome not found. Pages were rebuilt but not opened." >&2
  exit 0
fi

# Only the entry page is opened. The four consolidated pages are linked from it.
html_dir="$(cd outputs/consolid_html && pwd -W)"
"$CHROME" "file:///${html_dir}/rnitems.html" >/dev/null 2>&1 &
echo "Opened rnitems.html in Chrome."
