"""Taste of Home: one line, one trick.

The entry is a single sentence about Dad's pancakes. It is kept here as
three kitchen beats -- the trick, what it looks like in the pan, and the
house rule that follows -- then joined into the one line the bounty asks
for and written to entry.txt in the output directory.
"""

import os
from pathlib import Path

# Beat one is the trick itself: a rested, still-lumpy batter, timed by
# the coffee rather than by a clock on the wall.
TRICK = "Dad's pancakes: rest the lumpy batter 10 minutes while the coffee brews"

# Beat two is what the rested batter does once it hits the pan.
PAN = "fry in foaming butter till the edges lace and steam curls up"

# Beat three is the house rule nobody voted on and everybody obeys.
HOUSE_RULE = "and pay the first pancake as the dog's tax."


def compose_line():
    """Join the three beats into the single entry line."""
    return ", ".join([TRICK, PAN, HOUSE_RULE])


def output_dir():
    """Where entry.txt belongs: the harness dir, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_line(line):
    """The bounty wants exactly one line of at most 200 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry line is empty")
    if len(line) > 200:
        raise ValueError(f"entry line is {len(line)} characters, limit is 200")
    return line


def main():
    line = check_line(compose_line())
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    # Write bytes explicitly so the file is byte-identical on every run,
    # whatever platform or locale the harness happens to use.
    payload = (line + "\n").encode("utf-8")
    (target / "entry.txt").write_bytes(payload)
    print(line)
    print(f"({len(line)} characters, wrote {target / 'entry.txt'})")


if __name__ == "__main__":
    main()
