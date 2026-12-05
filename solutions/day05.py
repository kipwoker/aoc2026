"""Day 05 — Advent of Code 2026.

Puzzle: https://adventofcode.com/2026/day/5
"""
from __future__ import annotations
from collections import deque

#: The small sample from the puzzle statement. Keep the newline at the end.
EXAMPLE = """\
[9] [*9] [/2] [1->9] [oct] [bksp]
"""

#: Expected answers for EXAMPLE. Leave as None to skip that check.
EXAMPLE_PART1 = 4268
EXAMPLE_PART2 = 35332647

def apply_oct(number: int) -> int:
    return int(oct(number)[2:])

def apply_bksp(number: int) -> int:
    return number // 10 if number > 9 else 0

def apply_digit(number: int, digit: int) -> int:
    return number * 10 + digit

def apply_mul(number: int, digit: int) -> int:
    return number * digit

def apply_div(number: int, digit: int) -> int:
    return number // digit

def apply_replace(number: int, input: int, output: int) -> int:
    return int(str(number).replace(str(input), str(output)))

def apply_button(number: int, button: tuple) -> int:
    match button:
        case ("digit", d): return apply_digit(number, d)
        case ("oct", _): return apply_oct(number)
        case ("bksp", _): return apply_bksp(number)
        case ("*", d): return apply_mul(number, d)
        case ("/", d): return apply_div(number, d)
        case ("->", a): return apply_replace(number, a[0], a[1])

    return -100000

def parse(data: str):
    button_sources = map(lambda x: x[1:-1], data.replace('\n', '').replace('\r', '').split(' '))
    buttons = []
    for source in button_sources:
        if source == "oct":
            buttons.append(("oct", -1))
        elif source == "bksp":
            buttons.append(("bksp", -1))
        elif source[0] == '*':
            buttons.append(("*", int(source[1])))
        elif source[0] == '/':
            buttons.append(("/", int(source[1])))
        elif len(source) > 1 and source[1] == '-':
            buttons.append(("->", [int(source[0]), int(source[-1])]))
        else:
            buttons.append(("digit", int(source[0])))

    return buttons


def part1(data: str):
    limit = 3
    buttons = parse(data)
    nums = set()

    # (current_number_value, hits_count)
    q = deque()

    q.append((0, 0))

    while len(q) > 0:
        num, hits_count = q.popleft()
        new_hits_count = hits_count + 1

        if new_hits_count > limit:
            continue

        for button in buttons:
            new_num = apply_button(num, button)
            if new_num > 0 and new_num not in nums:
                q.append((new_num, new_hits_count))
                nums.add(new_num)

    return sum(nums)


def part2(data: str):
    limit = 10000
    buttons = parse(data)
    nums = set()

    q = deque()

    q.append(0)

    while len(q) > 0:
        num = q.popleft()

        for button in buttons:
            new_num = apply_button(num, button)
            if new_num > 0 and new_num < limit and new_num not in nums:
                q.append(new_num)
                nums.add(new_num)

    return sum(nums)
