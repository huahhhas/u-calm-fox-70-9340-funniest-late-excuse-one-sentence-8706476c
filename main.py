#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — entry program.

Writes one original, funny one-sentence excuse for arriving late to a
meeting to /output/entry.txt (or $ENTRY_OUTPUT when set).
"""
import os

ENTRY = ("Sorry I'm late \u2014 my satnav rerouted me through a flash mob "
         "rehearsal and I was legally obliged to stay for the encore.")

# Gate the line the same way the house scorer does: UTF-8 text, 1-199
# characters, not only whitespace, a single line.
assert ENTRY.count("\n") == 0, "entry must be a single line"
assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
assert ENTRY.strip(), "entry must not be only whitespace"
assert ENTRY.endswith("."), "entry must be one sentence"

def main():
    out = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
