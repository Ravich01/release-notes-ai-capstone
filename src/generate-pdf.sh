#!/usr/bin/env bash
# Generate a PDF from the current consolidated Markdown without syncing Jira
# or rebuilding the Markdown files.
#
# Usage (from the repo root, in Git Bash):
#   bash src/generate-pdf.sh complete
#   bash src/generate-pdf.sh review
#   bash src/generate-pdf.sh smefeedback
set -euo pipefail

cd "$(dirname "$0")/.."

if [ "$#" -ne 1 ]; then
  echo "Usage: bash src/generate-pdf.sh <complete|review|smefeedback>" >&2
  exit 2
fi

case "$1" in
  complete|review|smefeedback) ;;
  *) echo "Unknown PDF type: $1 (use complete, review, or smefeedback)" >&2; exit 2 ;;
esac

python src/render-html.py
python src/render-pdf.py "$1"
