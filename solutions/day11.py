"""Day 11 — Advent of Code 2026.

Puzzle: https://adventofcode.com/2026/day/11
"""
from __future__ import annotations

#: The small sample from the puzzle statement. Keep the newline at the end.
EXAMPLE = """\
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""

#: Expected answers for EXAMPLE. Leave as None to skip that check.
EXAMPLE_PART1 = 3545
EXAMPLE_PART2 = 40


def part1(data: str):
    lines = ["acc = 2026"]
    for line in data.splitlines():
        if line.find("if acc") != -1:
            lines.append(f'{line} else acc')
        else:
            lines.append(line)

    lines.append("print(acc)")
    program = "\n".join(lines)
    exec(program)

    return

def parse(line: str):
    parts = line.split()

    if parts[2] == "acc":
        operation = "add"
        x = int(parts[4])
    else:
        operation = "reverse"
        x = int(parts[2])

    if "if" in parts:
        condition = parts[-2]
        threshold = int(parts[-1])
    else:
        condition = None
        threshold = None

    return operation, x, condition, threshold


def merge(ranges):
    ranges.sort()
    result = []

    for l, r in ranges:
        if result and l <= result[-1][1] + 1:
            result[-1] = (result[-1][0], max(result[-1][1], r))
        else:
            result.append((l, r))

    return result


def part2(data: str):
    instructions = [parse(line) for line in data.splitlines()]

    ranges = [(2026, 2026)]

    for operation, x, condition, threshold in reversed(instructions):
        previous = []

        for l, r in ranges:
            if operation == "add":
                a = l - x
                b = r - x
            else:
                a = x - r
                b = x - l

            if condition == "<":
                b = min(b, threshold - 1)
            elif condition == ">":
                a = max(a, threshold + 1)

            if a <= b:
                previous.append((a, b))

            if condition == "<":
                a = max(l, threshold)
                b = r
            elif condition == ">":
                a = l
                b = min(r, threshold)
            else:
                continue

            if a <= b:
                previous.append((a, b))

        ranges = merge(previous)

    return sum(r - l + 1 for l, r in ranges)
