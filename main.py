#!/usr/bin/env python3
"""Writes the entry line: a dying laptop's last words (1-120 chars)."""
import argparse
import os
import sys

LINE = "1%. I've seen your search history, Dave — bury me with the charger and we never speak of 3:12 a.m."


def sanity_check(line: str) -> None:
    """Guard the brief's hard limits before anything is written."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 chars, got {len(line)}")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one clean line, no surrounding whitespace")


def main() -> int:
    sanity_check(LINE)
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--out-dir", default=None, help="Directory for entry.txt")
    args = parser.parse_args()
    out_dir = args.out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
