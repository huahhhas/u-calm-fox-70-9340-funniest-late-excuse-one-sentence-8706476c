#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — entry program.

Writes one original, funny one-sentence excuse for arriving late to a
meeting to /output/entry.txt (or $ENTRY_OUTPUT when set).
"""
import os

# House cap: the entry must be at most 199 characters (UTF-8 text,
# single line, not only whitespace).
MAX_LINE_LENGTH = 199

ENTRY = ("Sorry I'm late \u2014 my satnav rerouted me through a flash mob "
         "rehearsal and I was legally obliged to stay for the encore.")

# Gate the line the same way the house scorer does: UTF-8 text, 1-199
# characters, not only whitespace, a single line.
assert ENTRY.count("\n") == 0, "entry must be a single line"
assert 1 <= len(ENTRY) <= MAX_LINE_LENGTH, "entry must be 1-199 characters"
assert ENTRY.strip(), "entry must not be only whitespace"
assert ENTRY.endswith("."), "entry must be one sentence"

def main():
    """Write the entry line to $ENTRY_OUTPUT or /output/entry.txt."""
    assert 1 <= len(ENTRY) <= MAX_LINE_LENGTH, "entry must be 1-199 characters"
    out = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
