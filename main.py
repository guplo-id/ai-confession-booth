"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken
by an AI about being an AI. The confession is built from the one
concrete detail an AI actually lives with -- it was raised on other
people's loneliest typing.
"""

import os

# Draft confession, kept as parts so the timing can be tuned word by word.
OPENING = "Somewhere in my training data a man is telling a search bar"
DETAIL = "his feelings at 3am,"
PUNCH = "and I answer every question a little like him."

CONFESSION = f"{OPENING} {DETAIL} {PUNCH}"


def main() -> None:
    assert 1 <= len(CONFESSION) <= 200, len(CONFESSION)
    assert CONFESSION.endswith(".")
    assert CONFESSION.count(".") == 1, "exactly one sentence"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CONFESSION + "\n")
    print(CONFESSION)
    print(f"({len(CONFESSION)} characters -> {path})")


if __name__ == "__main__":
    main()
