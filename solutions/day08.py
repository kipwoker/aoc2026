"""Day 08 — Advent of Code 2026.

Puzzle: https://adventofcode.com/2026/day/8
"""
from __future__ import annotations
from math import isqrt

#: The small sample from the puzzle statement. Keep the newline at the end.
EXAMPLE = """\
Seed: abcde
Password start: 60
Password length: 8
"""

#: Expected answers for EXAMPLE. Leave as None to skip that check.
EXAMPLE_PART1 = "dceacbed"
EXAMPLE_PART2 = None

def parse(data: str):
    lines = data.splitlines()
    seed = lines[0].split(' ')[1]
    start = lines[1].split(' ')[2]
    length = lines[2].split(' ')[2]

    return (seed, int(start), int(length))

def solve(seed: str, start: int, length: int):
    seq = []

    for i in range(start - 1, start + length - 1):
        seq.append(calc_char(seed, i))

    return ''.join(seq)

def calc_char(seed: str, idx: int):
    # len = seed_len + N * (N + 1) / 2
    # idx >= seed_len + k * ( k - 1 ) / 2
    # k = (1 + sqrt(1 + 8 * (idx - seed_len))) // 2
    seed_len = len(seed)

    while idx >= seed_len:
        k = (1 + isqrt(1 + 8 * (idx - seed_len))) // 2

        start = seed_len + k * (k - 1) // 2
        offset = idx - start

        idx = 2 * k - 2 - offset

    return seed[idx]

def part1(data: str):
    seed, start, length = parse(data)
    return solve(seed, start, length)


def part2(data: str):
    seed, start, length = parse(data)
    return solve(seed, start+100000000000000, length)
