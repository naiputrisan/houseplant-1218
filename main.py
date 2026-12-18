"""Houseplant's one-line complaint, written to /output/entry.txt."""

import os

LINE = (
    "Day 7 without water: the spider living in my pot has started "
    "bringing me drinks. The spider. Your move."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "gate: entry.txt must be 1-160 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
