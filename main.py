#!/usr/bin/env python3
"""The Funniest Lazy One-Liner - Luis entry.

Writes exactly one lazy one-liner to /output/entry.txt (no trailing newline).
Python 3.13 stdlib only, no network, fully deterministic.
"""

from pathlib import Path

LINE = "My fitness tracker thinks I died on Tuesday: it hasn't logged a step since, and now it sends my family its condolences."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Length guard: the line must be 1-200 characters.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line must be 1-200 chars, got {len(LINE)}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    # Self-check: re-read the output and assert it is exactly the line.
    read_back = OUTPUT.read_text(encoding="utf-8")
    assert read_back == LINE, "output does not match the line"


if __name__ == "__main__":
    main()
