"""Day 02 — Advent of Code 2026.

Puzzle: https://adventofcode.com/2026/day/2
"""
from __future__ import annotations

#: The small sample from the puzzle statement. Keep the newline at the end.
EXAMPLE = """\
vbgyor
"""

#: Expected answers for EXAMPLE. Leave as None to skip that check.
EXAMPLE_PART1 = 30
EXAMPLE_PART2 = None

N = 6
BASE = "roygbv"

def get_index(ch):
    return BASE.index(ch)

def get_distance(current, next):
    if next > current:
        return next - current

    # current=b4 & next=o1 -> 6 + 1 - 4 = 3
    return N + next - current

def part1(data: str):
    cursor = 0
    total = 0
    for c in data:
        next = get_index(c)
        total += get_distance(cursor, next)
        cursor = next

    return total


def part2(data: str):
    counts = {get_index(x): data.count(x) for x in set(data)}
    cursor = 0
    next = 0
    total = 0

    while len(counts) > 0:
        count = counts.get(next)
        if count is not None and count > 0:
            if count == 1:
                counts.pop(next)
            else:
                counts[next] = count - 1

            total += get_distance(cursor, next)
            cursor = next
        else:
            next = (next - 1 + N) % N

    return total
