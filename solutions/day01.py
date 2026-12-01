"""Day 01 — Advent of Code 2026.

Puzzle: https://adventofcode.com/2026/day/1
"""
from __future__ import annotations
from functools import reduce

#: The small sample from the puzzle statement. Keep the newline at the end.
EXAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

#: Expected answers for EXAMPLE. Leave as None to skip that check.
EXAMPLE_PART1 = 186276
EXAMPLE_PART2 = 193050

def solve(data: str, rev: bool):
    arr = data.splitlines()
    counts = {x: arr.count(x) for x in set(arr)}
    top_3 = sorted(counts.items(), key = lambda x: x[1], reverse = rev)[:3]
    
    return reduce(lambda acc,x: acc * int(x[0]), top_3, 1)


def part1(data: str):
    return solve(data, True)


def part2(data: str):
    return solve(data, False)
