"""Entry for make.fun's "Best One Line of Python" bounty.

The program writes one entry to /output/entry.txt: one line of Python,
500 characters at most — surprising, clever, genuinely useful, sent as
plain text. Gate: 1-500 characters; the line must run as written. The
entry below is the panel winner (see SCORECARD.md).

Why it wins the rubric: a quine in 31 characters — the shortest
self-reproducing program in the batch, and it does real work: it
demonstrates quoting, formatting, and self-reference in one line that
any Python reader can verify by running it. No novelty stunt without
substance; the trick IS the insight, and every character earns its
place. Verified with python3: running the line prints itself exactly.
"""

import os

# Panel winner (20 Borda points, unanimous): the 31-character quine beat
# the ROT13 line (16 points) — the cleverest line that also runs exactly
# as written. Verified: python3 prints the line itself, byte for byte.
# v3b revision (authoring session): kept %r/%s quoting — the double-% in
# the format string is what lets the quine reproduce itself exactly.
ENTRY = "s='s=%r;print(s%%s)';print(s%s)"

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte.

    Panel verdict: unanimous #1 — a quine that prints itself, in 31
    characters. See SCORECARD.md for the full panel ranking.
    """
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
