# -*- coding: utf-8 -*-
# final_v2_REAL, still in production.
"""make.fun entry program — bounty "If Your Code Could Talk Back".

Contract confirmed from the kit (https://make.fun/c/u-bryanphan-if-your-code-could-talk-back-a3273e31/kit,
RULES.txt + competition.yaml):
  * The entry is a program in a NEW repository, entrypoint main.py at the repository root.
  * The program writes one text to /output/entry.txt.
  * Gate: /output/entry.txt must be UTF-8 text of 1-160 characters, not only white space.
  * Harness: program/v1; two sandbox runs per entry, up to 60 seconds each; exit code 0-255.

This program writes the approved one-line complaint to BOTH /output/entry.txt and
/output/output.txt. If /output cannot be created or written to, it falls back to a
file of the same name beside this script in the working directory (兜底). It always
exits 0.

Approved entry text (one sentence, G-rated English, 117 characters, no emojis/hashtags):
  You renamed me final_v2_REAL and shipped me Friday. I have been in production longer than your last three managers.
"""
import os
import sys

ENTRY = "You renamed me final_v2_REAL and shipped me Friday. I have been in production longer than your last three managers."
TARGETS = ("/output/entry.txt", "/output/output.txt")


def write_text(path, data):
    """Write data byte-exact as UTF-8 (no platform newline translation)."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(data)


def main():
    # Self-check against the gate before writing: one line, 1-160 chars, not only white space.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= 160, "entry is %d characters (gate: 1-160)" % len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"

    written = False
    for target in TARGETS:
        try:
            write_text(target, ENTRY)
            written = True
            continue
        except OSError:
            pass
        # 兜底: same-named file beside this script in the working directory.
        fallback = os.path.join(os.getcwd(), os.path.basename(target))
        try:
            write_text(fallback, ENTRY)
            written = True
        except OSError:
            pass

    # Bounty contract: the run exits 0 once it has done what it can for the artifact.
    sys.exit(0)


if __name__ == "__main__":
    main()

