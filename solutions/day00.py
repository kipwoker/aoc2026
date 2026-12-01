"""Day 00 — warm-up demo (not a real puzzle).

Reference for the shape of a day module, and something to run before the
season starts. Each line of the input holds one integer; part 1 sums them,
part 2 sums their squares.
"""
from __future__ import annotations

EXAMPLE = """\
1
2
3
4
"""

EXAMPLE_PART1 = 10
EXAMPLE_PART2 = 30


def part1(data: str) -> int:
    return sum(int(line) for line in data.splitlines())


def part2(data: str) -> int:
    return sum(int(line) ** 2 for line in data.splitlines())
