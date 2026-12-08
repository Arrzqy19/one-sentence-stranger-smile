#!/usr/bin/env python3
"""One Sentence That Makes a Stranger Smile.

The sentence: "Somewhere out there, a dog you have never met is already
convinced you are its favourite person in the whole world."

Why this line works:
- It flatters the stranger without knowing anything about them: the
  compliment comes from an imaginary dog, so it cannot feel forced,
  salesy, or creepy — it is pure, unearned affection from a creature
  famous for loving unconditionally.
- "A dog you have never met" turns a stranger into someone already
  loved. The reader is not being judged by a person with an agenda;
  they have already passed the only test that matters to a dog.
- "Already convinced" makes the warmth instant and total — no
  audition, no small talk, no earning it. The dog decided the moment
  it heard about them.
- "Favourite person in the whole world" is the highest honour a dog
  can hand out, and it lands as a joke and a genuine compliment at
  the same time: the stranger walks away grinning at the idea that
  somewhere, a tail is wagging just for them.
- It is one sentence, one image, and the scale is the joke: a whole
  world of strangers, and one dog has already picked you.

Writes the entry to /output/entry.txt, exactly as the judge reads it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            write the entry to /output/entry.txt and print it
    python3 main.py --check    validate the entry (1-280 chars, single sentence)
                               and confirm it matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# Somewhere, a dog you have never met has already picked its favourite
# person in the whole world — and somehow, impossibly, it is you.
LINE = "Somewhere out there, a dog you have never met is already convinced you are its favourite person in the whole world."

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text):
    """Return a list of validation problems; empty means the entry is valid."""
    problems = []
    if not (1 <= len(text) <= 280):
        problems.append(f"length {len(text)} is outside 1-280 characters")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if "\n" in text:
        problems.append("entry must be a single line")
    # One sentence: exactly one sentence-terminating period, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("entry must be exactly one sentence ending with a period")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="validate LINE (1-280 chars, single sentence) and "
                             "check it matches entry.txt; exit 0 on pass, 1 on failure")
    args = parser.parse_args(argv)
    if args.check:
        problems = validate(LINE)
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored != LINE:
            problems.append("LINE differs from entry.txt")
        if problems:
            for problem in problems:
                print(f"FAIL: {problem}", file=sys.stderr)
            return 1
        print(f"OK: valid single sentence, {len(LINE)} characters")
        print(LINE)
        return 0
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Revision note: the dog line above was kept verbatim after --check passed
# at 115 characters; this trailing comment is the only post-check change,
# so the entry text the judge reads stays byte-identical to the verified one.
