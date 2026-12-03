"""Day 03 — Advent of Code 2026.

Puzzle: https://adventofcode.com/2026/day/3
"""
from __future__ import annotations

#: The small sample from the puzzle statement. Keep the newline at the end.
EXAMPLE = """\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""

#: Expected answers for EXAMPLE. Leave as None to skip that check.
EXAMPLE_PART1 = None
EXAMPLE_PART2 = None


def part1(data: str):
    lines = data.splitlines()
    m, n = len(lines), len(lines[0])
    counter = 0

    for i in range(m):
        for j in range(n):
            if lines[i][j] == '#':
                for k in range(1, min(m - i, n - j)):
                    if lines[i + k][j] == '#' and lines[i][j + k] == '#' and lines[i + k][j + k] == '#':
                        counter += 1

    return counter



def part2(data: str):
    lines = data.splitlines()
    m, n = len(lines), len(lines[0])

    points = {
        (i, j)
        for i in range(m)
        for j in range(n)
        if lines[i][j] == '#'
    }

    counter = 0
    visited = set()

    for i, j in points:
        for i2, j2 in points:
            di, dj = i2 - i, j2 - j
            if di == 0 and dj == 0:
                continue

            i3, j3 = i - dj, j + di
            i4, j4 = i2 - dj, j2 + di

            candidate = frozenset([(i, j), (i2, j2), (i3, j3), (i4, j4)])

            if candidate.issubset(points) and candidate not in visited:
                counter += 1
                visited.add(candidate)

    return counter
