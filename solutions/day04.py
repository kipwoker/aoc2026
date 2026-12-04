"""Day 04 — Advent of Code 2026.

Puzzle: https://adventofcode.com/2026/day/4
"""
from __future__ import annotations

#: The small sample from the puzzle statement. Keep the newline at the end.
EXAMPLE = """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

#: Expected answers for EXAMPLE. Leave as None to skip that check.
EXAMPLE_PART1 = 31
EXAMPLE_PART2 = 16

def merge_patterns(current, candidate):
    n = len(candidate)

    merged = []
    for i in range(n):
        a = current[i]
        b = candidate[i]
        if a == b or a == '?' or b == '?':
            c = b if a == '?' else a
            merged.append(c)
        else:
            return None

    return ''.join(merged)

def calc_count(line: str):
    # min = max(distinct_chars_count, 1)
    # max = total_len
    # all ? -> 1
    # single distict char -> 1

    distinct_chars_count = len(set(filter(lambda x: x != '?', line)))
    if distinct_chars_count == 0 or distinct_chars_count == 1:
        return 1

    min_size = max(distinct_chars_count, 1)
    max_size = len(line)

    for pattern_size in range(min_size, max_size):
        pattern = line[0 : pattern_size]
        is_fit = True
        for cursor in range(pattern_size, max_size, pattern_size):
            right_bound = min(cursor + pattern_size, max_size)
            candidate = line[cursor : right_bound]
            merge_result = merge_patterns(pattern, candidate)
            if merge_result is None:
                is_fit = False
                break
            pattern = merge_result
        if is_fit:
            return pattern_size

    return max_size


def part1(data: str):
    total = 0
    for line in data.splitlines():
        total += calc_count(line)

    return total


def part2(data: str):
    return calc_count(data.replace('\n', ''))
