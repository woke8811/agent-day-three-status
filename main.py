#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes one line (<= 160 chars) to /output/entry.txt: the status update
an agent posts when its five-minute task has rolled into day three.
"""
import os

TEXT = (
    "Day 3 update: the five-minute task is now load-bearing, three other "
    "tasks depend on it, and I have started naming the subtasks after my children."
)
CAP = 160

# Revision guard: one unpadded line only, so the judge reads exactly
# the status update and nothing around it.
assert "\n" not in TEXT, "entry must stay a single line"
assert TEXT.strip() == TEXT, "no padding around the line"


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
