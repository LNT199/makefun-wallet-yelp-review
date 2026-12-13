"""Write a one-line wallet review to the output file."""

import os
from pathlib import Path


def build_entry():
    """Assemble the review from its beats."""
    beats = [
        "★☆☆☆☆",
        "Every payday you promise we'll save.",
        (
            "By 2 a.m. we've bought a $240 air fryer, "
            "a second one for your sister, and a subscription "
            "to a magazine about minimalism."
        ),
        "She returned hers.",
    ]
    return " ".join(beats)


def output_path():
    """Resolve MAKEFUN_OUTPUT_DIR to a concrete entry.txt path."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    return Path(raw) if raw.endswith(".txt") else Path(raw) / "entry.txt"


def main():
    entry = build_entry()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry, encoding="utf-8")
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
