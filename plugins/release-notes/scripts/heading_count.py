#!/usr/bin/env python3
"""Count the words in a Jira heading the way jira-ticket-heading defines it.

Rules (plugins/release-notes/skills/jira-ticket-heading/SKILL.md, Counting):
  - Split on spaces. Drop tokens with no letter or digit (punctuation only).
  - Keep ticket ids (NW-1042) and numbers (40%) as words.
  - Drop a, an and the, in any case. Nothing else is dropped.

Usage:
  python plugins/release-notes/scripts/heading_count.py "Added dark mode option in Settings"
  python plugins/release-notes/scripts/heading_count.py "Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely"

Output is JSON: {"count", "words", "too_long", "short_heading"}.
  count         the counted words
  words         the counted words, in order
  too_long      True if count is more than 9
  short_heading the first 9 counted words, joined (only set when too_long)
"""
import argparse
import json
import re
import sys

LIMIT = 9
ARTICLES = {"a", "an", "the"}


def counted_words(heading):
    words = []
    for token in heading.split():
        if not re.search(r"[A-Za-z0-9]", token):
            continue
        if token.lower() in ARTICLES:
            continue
        words.append(token)
    return words


LABEL = re.compile(r"^Sample \d+ C\d+:\s*")  # "Sample N Cx:" is a label, not part of the heading


def analyse(heading):
    words = counted_words(heading)
    too_long = len(words) > LIMIT
    short = None
    if too_long:
        short = " ".join(counted_words(LABEL.sub("", heading))[:LIMIT])
    return {
        "count": len(words),
        "words": words,
        "too_long": too_long,
        "short_heading": short,
    }


def main():
    parser = argparse.ArgumentParser(description="Count Jira heading words (9-word limit, a/an/the not counted).")
    parser.add_argument("heading", nargs="+", help="the heading text")
    args = parser.parse_args()
    print(json.dumps(analyse(" ".join(args.heading)), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
