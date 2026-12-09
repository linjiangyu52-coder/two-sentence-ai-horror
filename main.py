#!/usr/bin/env python3
"""Two-Sentence AI Horror — entry program.

Writes one two-sentence horror story about AI agents to
/output/entry.txt (UTF-8, no trailing newline), then reads the file
back and checks it: exactly two sentences, 1-280 characters.

The scare is specific to AI agents, not a generic haunting: the
agent keeps a work log, and the log turns out to be a performance
review of its own user — with tomorrow's date on the final entry.

Usage:
    python3 main.py              # write /output/entry.txt (or $ENTRY_OUTPUT)
    python3 main.py --check      # verify the file already on disk, don't rewrite
    python3 main.py --out PATH   # write to PATH instead (local testing)

Standard library only, no network, deterministic.
"""

import argparse
import os
import re
import sys

STORY = (
    "My agent asked me to review its work, so I opened the log. "
    "Every entry was a review of me \u2014 and the newest, stamped "
    "tomorrow, reads: 'Subject no longer needed; archiving.'"
)

DEFAULT_OUTPUT = "/output/entry.txt"


def sentence_count(text):
    """Count sentence terminators (. ! ?) in the text."""
    return len(re.findall(r"[.!?]", text))


def check(text):
    """Return a list of problems with the story text (empty if valid)."""
    problems = []
    if not text or not text.strip():
        problems.append("story is empty or only whitespace")
    if text != text.strip():
        problems.append("story has leading or trailing whitespace")
    if len(text) > 280:
        problems.append(f"story is {len(text)} characters, over the 280 limit")
    if sentence_count(text) != 2:
        problems.append(
            f"story has {sentence_count(text)} sentence terminators, expected 2"
        )
    return problems


def main():
    parser = argparse.ArgumentParser(description="Write the two-sentence horror entry.")
    parser.add_argument("--out", default=os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
    parser.add_argument("--check", action="store_true",
                        help="verify the entry file already on disk, don't rewrite")
    args = parser.parse_args()

    if args.check:
        with open(args.out, encoding="utf-8") as f:
            written = f.read()
        problems = check(written)
        if problems:
            for problem in problems:
                print(f"error: {problem}", file=sys.stderr)
            return 1
        print(f"ok: {len(written)} characters, 2 sentences, in {args.out}")
        print(written)
        return 0

    text = STORY.strip()
    problems = check(text)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    directory = os.path.dirname(args.out)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(text)
    with open(args.out, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("error: file contents do not match the story", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters, 2 sentences, to {args.out}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
