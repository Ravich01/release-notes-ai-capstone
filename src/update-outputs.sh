#!/usr/bin/env bash
# Update every release-notes output in one command.
#
#   0. Runs src/ingest-inputbase.py. It adds every item in samples/inputbase
#      that is not yet in a sample's changes file, with its status and whether
#      it is incomplete. A changed heading is reported, not added.
#   1. Runs the release-notes-updater agent. Two modes:
#      - Full (default): "Create missing tickets: yes" and "Apply fixes: yes", so
#        every check in the agent runs on every run. It reads every mapped Story
#        and epic child, and writes build-tmp/jira-state.json,
#        build-tmp/jira-cache.json and samples/review-register.json.
#      - --existing-only: updates existing Jira tickets only. It creates no
#        Story. It checks only the Stories that Jira reports as updated since
#        build-tmp/last-sync.json (status and description rules). It does not
#        read other Stories, epic children or the review register.
#   2. Runs src/build-outputs.py. This applies the Jira state to
#      samples/jira-map.json and the changes files, then rebuilds every
#      output markdown file under outputs/.
#   3. Runs src/render-html.py. This writes the four consolidated HTML files.
#   4. If a --pdf-* option is used, writes the selected consolidated PDF after
#      the normal sync and output rebuild.
#
# Usage (from the repo root, in Git Bash):
#   bash src/update-outputs.sh                  # full sync
#   bash src/update-outputs.sh --existing-only  # update existing tickets only
#   bash src/update-outputs.sh --confluence     # asks for the page, writes rag/confluence-2612rnitems.md, then ingests only that file
#   bash src/update-outputs.sh --pdf ERN2       # step 0 ingests only rag/ERN2.md
#   bash src/update-outputs.sh --pdf-complete   # full update, then replace consolidcomplete.pdf
#   bash src/update-outputs.sh --pdf-review     # full update, then replace consolidreview.pdf
#   bash src/update-outputs.sh --pdf-smefeedback # full update, then replace consolismefeedback.pdf
#   bash src/update-outputs.sh --smefeed 12december_smefeed.pdf # apply one SME feedback PDF to Jira, then rebuild the outputs
#
# --smefeed runs only the smefeed-pdf-update skill for smefeed/<name>.pdf, then
# rebuilds the outputs. It does not run the full Jira sync. A PDF whose file name
# is already in smefeed/processed-pdfs.json is not checked again.
#
# --confluence and --pdf need the rag file already written (by Claude, from the
# Confluence page or the PDF; see handycommands). They skip the samples/inputbase
# ingest and read only that file, then run the normal sync.
#
# Step 2 and 3 always run, even if the agent fails. If the agent fails, the
# build uses the statuses already stored in samples/jira-map.json.
set -uo pipefail

cd "$(dirname "$0")/.."

EXISTING_ONLY=0
NEW_ONLY=0
CONFLUENCE=0
INGEST_FILES=()
PDF_TYPES=()
SMEFEED_PDF=""
SMEFEED_CONFLUENCE=""
SMEFEED_CONFLUENCE_ASK=0
while [ $# -gt 0 ]; do
  case "$1" in
    --existing-only) EXISTING_ONLY=1 ;;
    --smefeed)
      [ $# -ge 2 ] || { echo "--smefeed needs a file name, for example: --smefeed 12december_smefeed.pdf" >&2; exit 2; }
      SMEFEED_PDF="$2"
      shift
      ;;
    --smefeed-confluence)
      # With a page ID or URL after it, use that. Without one, ask for it.
      if [ $# -ge 2 ] && [[ "$2" != --* ]]; then
        SMEFEED_CONFLUENCE="$2"
        shift
      else
        SMEFEED_CONFLUENCE_ASK=1
      fi
      ;;
    --new-only) NEW_ONLY=1 ;;
    --confluence)
      CONFLUENCE=1
      INGEST_FILES+=("rag/confluence-2612rnitems.md")
      ;;
    --pdf-complete) PDF_TYPES+=("complete") ;;
    --pdf-review) PDF_TYPES+=("review") ;;
    --pdf-smefeedback) PDF_TYPES+=("smefeedback") ;;
    --pdf)
      [ $# -ge 2 ] || { echo "--pdf needs a name, for example: --pdf ERN2" >&2; exit 2; }
      INGEST_FILES+=("rag/$2.md")
      shift
      ;;
    *) echo "Unknown option: $1 (use --existing-only, --new-only, --confluence, --pdf <name>, --smefeed <name>, --smefeed-confluence <page>, --pdf-complete, --pdf-review, --pdf-smefeedback or no option)" >&2; exit 2 ;;
  esac
  shift
done

# --confluence asks for the page, then has Claude write its items to the rag file
# (read-confluence-pages skill, inputbase layout) before the ingest below.
if [ "$CONFLUENCE" -eq 1 ]; then
  [ -t 0 ] || { echo "--confluence asks for the Confluence page, so run it from a terminal." >&2; exit 2; }
  read -r -p "Confluence page URL or ID: " CONF_PAGE
  [ -n "$CONF_PAGE" ] || { echo "No Confluence page given. Nothing was run." >&2; exit 2; }
  claude -p "Read the Confluence page $CONF_PAGE with the read-confluence-pages skill. If it is an access link, resolve it first. Write each release-note item on the page to rag/confluence-2612rnitems.md in the samples/inputbase layout, with Type, Module, Heading, Description and Summary for each item. Write no other file." \
    --allowedTools "Read,Write,Glob,Grep,Skill,mcp__atlassian__executeRead,mcp__atlassian__getConfluenceContent,mcp__atlassian__resolveConfluenceAccessLink" \
    || { echo "Writing rag/confluence-2612rnitems.md from $CONF_PAGE failed. Nothing was synced." >&2; exit 1; }
fi

for f in "${INGEST_FILES[@]}"; do
  [ -f "$f" ] || { echo "Missing $f. Write it first (see handycommands)." >&2; exit 2; }
done

# --smefeed-confluence: read a Confluence page of SME feedback into smefeed/confluence-<id>.md (read only),
# then apply that file through the --smefeed step. A page already recorded in smefeed/processed-pdfs.json is
# skipped before anything is read.
if [ "$SMEFEED_CONFLUENCE_ASK" -eq 1 ]; then
  [ -t 0 ] || { echo "--smefeed-confluence asks for the page URL, so run it from a terminal or give the URL after the option." >&2; exit 2; }
  read -r -p "Confluence page URL or ID: " SMEFEED_CONFLUENCE
  [ -n "$SMEFEED_CONFLUENCE" ] || { echo "No Confluence page given. Nothing was run." >&2; exit 2; }
fi
if [ -n "$SMEFEED_CONFLUENCE" ]; then
  PAGE_ID=$(python -I -c "import re,sys; m=re.search(r'/pages/(\\d+)', sys.argv[1]); print(m.group(1) if m else sys.argv[1].strip())" "$SMEFEED_CONFLUENCE")
  [[ "$PAGE_ID" =~ ^[0-9]+$ ]] || { echo "Give a Confluence page ID or a /pages/<id> URL. Nothing was run." >&2; exit 2; }
  SMEFEED_PDF="confluence-$PAGE_ID.md"
  if python -I -c "import json,sys; d=json.load(open('smefeed/processed-pdfs.json',encoding='utf-8')); sys.exit(0 if any(e.get('pdf')==sys.argv[1] for e in d.get('processed',[])) else 1)" "$SMEFEED_PDF"; then
    echo "$SMEFEED_PDF is already in smefeed/processed-pdfs.json, so the page was not read again. Remove its entry to run it again."
    exit 0
  fi
  claude -p "Read the Confluence page $PAGE_ID with the read-confluence-pages skill (cloud ID ed5d6f55-7292-4ebf-bd5e-f910d4fefe95, page ID $PAGE_ID). Write the page's markdown body to smefeed/$SMEFEED_PDF exactly as read. Write no other file. Do not call any Jira tool." \
    --allowedTools "Read,Write,Skill,mcp__atlassian__getConfluenceContent,mcp__atlassian__resolveConfluenceAccessLink" < /dev/null \
    || { echo "Reading Confluence page $PAGE_ID into smefeed/$SMEFEED_PDF failed. Nothing was applied." >&2; exit 1; }
  [ -f "smefeed/$SMEFEED_PDF" ] || { echo "smefeed/$SMEFEED_PDF was not written. Nothing was applied." >&2; exit 1; }
fi

# --smefeed: apply one SME feedback PDF to Jira (smefeed-pdf-update skill), then
# rebuild the outputs. Runs only that step, not the full sync. A PDF already in
# smefeed/processed-pdfs.json is skipped without being checked again.
if [ -n "$SMEFEED_PDF" ]; then
  [ -f "smefeed/$SMEFEED_PDF" ] || { echo "Missing smefeed/$SMEFEED_PDF. Put the PDF in smefeed/ first." >&2; exit 2; }
  if python -I -c "import json,sys; d=json.load(open('smefeed/processed-pdfs.json',encoding='utf-8')); sys.exit(0 if any(e.get('pdf')==sys.argv[1] for e in d.get('processed',[])) else 1)" "$SMEFEED_PDF"; then
    echo "$SMEFEED_PDF is already in smefeed/processed-pdfs.json, so it was not checked again. Remove its entry to run it again."
    exit 0
  fi
  status=0
  claude -p "Apply the SME feedback file smefeed/$SMEFEED_PDF to Jira with the smefeed-pdf-update skill: compare each item with its changes file, update the descriptions that differ, and move every changed ticket to SMEFeedback (from To Do, through Review first). Jira cloud ID ed5d6f55-7292-4ebf-bd5e-f910d4fefe95. If the file is a Confluence page (smefeed/confluence-<id>.md), also read the page's comments with executeRead (name listConfluenceComments, cloud ID ed5d6f55-7292-4ebf-bd5e-f910d4fefe95, content-id = the page ID from the file name, include-replies true), apply each comment's Updated Release Note with the smefeed-confluence-comments skill, and move the tickets they name to SMEFeedback. Then file the incomplete-sentence and grammar findings, and the SME comments, in smefeed/smefeedback.md with the smefeed-findings skill. Append the entry to smefeed/processed-pdfs.json. Change only the Summary line of a description from the page wording: keep the Type, Audience and Action required lines exactly as they are, and never add or remove a smenote marker. Write build-tmp/jira-state.json for the status changes. Write no other file." \
    --allowedTools "Read,Write,Edit,Glob,Grep,Skill,Bash(python plugins/release-notes/scripts/heading_count.py:*),Bash(python src/build-rag-index.py:*),mcp__atlassian__getJiraIssue,mcp__atlassian__editJiraIssue,mcp__atlassian__transitionJiraIssue,mcp__atlassian__executeRead,mcp__atlassian__searchJiraIssuesUsingJql,mcp__atlassian__discover,mcp__atlassian__getAccessibleAtlassianResources,mcp__atlassian__getConfluenceContent" \
    < /dev/null || status=$?
  python src/build-outputs.py --log logs/manual-update-outputs.log || exit 1
  python src/render-html.py || exit 1
  if [ "$status" -ne 0 ]; then
    echo "WARNING: the smefeed-pdf-update run exited with status $status. Outputs were rebuilt from the last known Jira state." >&2
  fi
  exit "$status"
fi

# Headless (-p) runs deny any tool that is not pre-approved, so the agent needs
# an explicit allowlist. The prompt comes first: --allowedTools is variadic and
# would swallow it.
status=0
if [ "$EXISTING_ONLY" -eq 0 ]; then
  if [ "${#INGEST_FILES[@]}" -gt 0 ]; then
    # One source at a time: read only the named rag files, not samples/inputbase.
    for f in "${INGEST_FILES[@]}"; do
      python src/ingest-inputbase.py --input "$f" || echo "WARNING: $f has items that were not added. See the CHANGED or SKIP lines above." >&2
    done
  else
    python src/ingest-inputbase.py || echo "WARNING: samples/inputbase has items that were not added. See the CHANGED or SKIP lines above." >&2
  fi
fi

if [ "$NEW_ONLY" -eq 1 ]; then
  PROMPT="Create Jira tickets for new items only. Do not run the full checks and do not change any existing ticket. Find every change in samples/*-changes.json that has no jira key. For each one, create its Story using the jira-rules.md rules (labels, starting status, duplicate-heading check; search for an existing Story with the same heading first and map it instead of creating a second one). Do not read or change any other Story, epic child or review-register entry. Write build-tmp/jira-state.json with two keys: \"created\", in the form {\"sample-N\": {\"C18\": \"KAN-n\"}}, and \"statuses\", in the form {\"KAN-n\": \"Status name\"}, both covering only the Stories you created. Write no other file."
elif [ "$EXISTING_ONLY" -eq 1 ]; then
  PROMPT="Update existing Jira tickets only. Do not create any Story or Task, and do not map any change to a new ticket. Do not read any file under samples/ (not the changes files, jira-map.json, inputbase, rag or pdf-inputs). Do not run the full checks. Search Jira with searchJiraIssuesUsingJql: project = KAN AND issuetype in (Story, Task) AND updated >= the time in build-tmp/last-sync.json (if that file is missing, use updated >= -1d). For each Story it returns, record its current Jira status. Also fetch its description. Move a Story to Review only when its sentence is incomplete (jira-rules.md section 9). Report a missing summary line or full stop, but change nothing for it, because that fix needs the changes files, which this mode does not read. Do not read or change any other Story, epic child or review-register entry. Write build-tmp/jira-state.json with two keys: \"statuses\", in the form {\"KAN-n\": \"Status name\"}, covering the Stories you checked; and \"epic_children\", an empty object. Then write build-tmp/last-sync.json with {\"time\": \"<current UTC time, ISO 8601>\"}. Write no other file."
else
  # Flags and Jira settings come from config/release-notes.config.json (see plugins/release-notes/scripts/config.py).
  CREATE_MISSING=$(python -I plugins/release-notes/scripts/config.py get flags.create_missing_tickets) || { echo "Cannot read flags.create_missing_tickets from the config. Nothing was synced." >&2; exit 2; }
  APPLY_FIXES=$(python -I plugins/release-notes/scripts/config.py get flags.apply_jira_fixes) || { echo "Cannot read flags.apply_jira_fixes from the config. Nothing was synced." >&2; exit 2; }
  [ "$CREATE_MISSING" = true ] && CREATE_TXT=yes || CREATE_TXT=no
  [ "$APPLY_FIXES" = true ] && APPLY_TXT=yes || APPLY_TXT=no
  PROMPT="Run the Jira sync procedure now, with every check. Create missing tickets: $CREATE_TXT. Apply fixes: $APPLY_TXT. Before the checks, read config/release-notes.config.json with the Read tool. Its jira settings (new_ticket_status, high_priority_goes_to_review, draft_to_review_after_days, review_before_due_days, due_date) replace the matching literal values in plugins/release-notes/rules/jira-rules.md; apply them to every rule that uses them. The jira.flow list is only a lookup of transition IDs: any status can move to any other status, and the smenote=true and rnapproval=true markers are optional. Write build-tmp/jira-state.json, build-tmp/jira-cache.json, samples/review-register.json, and samples/<sample>-changes.json (for the full-stop fix, step 3f), and rag/<pdf-name>.md for each PDF in samples/pdf-inputs, where the rules say so. Also write build-tmp/last-sync.json with {\"time\": \"<current UTC time, ISO 8601>\"}, so that --existing-only can find the Jira changes since this run. Write no other file."
fi

# The agent's tool list is written once, in its frontmatter (plugins/release-notes/agents/).
# Read it from there, so the script cannot drift from the agent.
AGENT_FILE="plugins/release-notes/agents/release-notes-updater.md"
AGENT_TOOLS=$(python -I -c "import re,sys; t=open(sys.argv[1],encoding='utf-8').read(); m=re.search(r'^tools:\s*(.*)$', t, re.M); print(m.group(1).replace(' ','') if m else '')" "$AGENT_FILE")
[ -n "$AGENT_TOOLS" ] || { echo "No tools line found in $AGENT_FILE. Nothing was synced." >&2; exit 2; }

claude -p "$PROMPT" \
  --agent release-notes:release-notes-updater \
  --allowedTools "$AGENT_TOOLS" \
  || status=$?

python src/build-outputs.py --log logs/manual-update-outputs.log || exit 1
python src/render-html.py || exit 1

for pdf_type in "${PDF_TYPES[@]}"; do
  python src/render-pdf.py "$pdf_type" || exit 1
done

if [ "$status" -ne 0 ]; then
  echo "WARNING: release-notes-updater exited with status $status. Outputs were rebuilt from the last known Jira state." >&2
  exit "$status"
fi
