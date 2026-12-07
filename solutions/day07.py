"""Day 07 — Advent of Code 2026.

Puzzle: https://adventofcode.com/2026/day/7
"""
from __future__ import annotations
from collections import defaultdict, deque
from fractions import Fraction

#: The small sample from the puzzle statement. Keep the newline at the end.
EXAMPLE = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

#: Expected answers for EXAMPLE. Leave as None to skip that check.
EXAMPLE_PART1 = "10185,13797"
EXAMPLE_PART2 = None

def parse(data: str):
    lines = data.splitlines()
    
    # tuple:
    # - kind: abs | rel | between
    # - subject
    # - payload
    instructions = []

    for line in lines:
        parts = line.split(' ')
        subject = parts[0]

        kind = ""
        payload = {}
        if parts[2] == "at":
            kind = "abs"
            x,y = parts[3].split(',')
            payload = (int(x), int(y))
        elif parts[2] == "between":
            kind = "between"
            payload = (parts[3], parts[5])
        else:
            kind = "rel"
            x,y = parts[2].split(',')
            payload = (int(x), int(y), parts[4])

        instructions.append((kind, subject, payload))

    return instructions

def calc_object_place(obj_map, instruction) -> tuple | None:
    kind, _, payload = instruction

    if kind == "abs":
        return payload
    
    if kind == "rel":
        dx,dy,base = payload
        if base not in obj_map:
            return None

        x,y = obj_map[base]

        return (dx + x, dy + y)

    if kind == "between":
        l, r = payload
        if l not in obj_map or r not in obj_map:
            return None
        
        lx,ly = obj_map[l]
        rx,ry = obj_map[r]

        x = (lx + rx) // 2
        y = (ly + ry) // 2

        return (x, y)

    return -1


def place_objects(ins: list, stop: str):
    obj_map = dict()

    q = deque(ins)

    while len(q) > 0 and stop not in obj_map:
        instruction = q.popleft()
        _, subject, _ = instruction
        if subject in obj_map:
            continue

        result = calc_object_place(obj_map, instruction)
        #print("Result: ", instruction, " -> ", result)
        if result is None:
            q.append(instruction)
        else:
            obj_map[subject] = result

    return obj_map

def gauss(data: str, target: str):
    instructions = parse(data)

    nodes = set()
    equations = []

    for kind, subject, payload in instructions:
        nodes.add(subject)

        coeffs = defaultdict(int)
        rhs = (0, 0)

        if kind == "abs":
            x, y = payload
            coeffs[subject] = 1
            rhs = (x, y)

        elif kind == "rel":
            dx, dy, base = payload
            nodes.add(base)

            coeffs[subject] += 1
            coeffs[base] -= 1
            rhs = (dx, dy)

        elif kind == "between":
            left, right = payload
            nodes.update((left, right))

            coeffs[subject] += 2
            coeffs[left] -= 1
            coeffs[right] -= 1

        equations.append((coeffs, rhs))

    if target not in nodes:
        raise ValueError(f"Unknown target: {target}")

    names = list(nodes)
    indexes = {name: i for i, name in enumerate(names)}
    n = len(names)

    results = []

    for axis in range(2):
        matrix = []

        for coeffs, rhs in equations:
            row = [Fraction(0) for _ in range(n + 1)]

            for name, value in coeffs.items():
                row[indexes[name]] += value

            row[n] = Fraction(rhs[axis])

            matrix.append(row)

        pivot_row = 0
        pivots = []

        for col in range(n):
            pivot = next(
                (
                    r for r in range(pivot_row, len(matrix))
                    if matrix[r][col] != 0
                ),
                None
            )

            if pivot is None:
                continue

            matrix[pivot_row], matrix[pivot] = (
                matrix[pivot],
                matrix[pivot_row]
            )

            divisor = matrix[pivot_row][col]

            matrix[pivot_row] = [
                v / divisor
                for v in matrix[pivot_row]
            ]

            for r in range(len(matrix)):
                if r == pivot_row:
                    continue

                factor = matrix[r][col]

                if factor:
                    matrix[r] = [
                        a - factor * b
                        for a, b in zip(
                            matrix[r],
                            matrix[pivot_row]
                        )
                    ]

            pivots.append(col)
            pivot_row += 1

            if pivot_row == len(matrix):
                break

        for row in matrix:
            if (
                all(v == 0 for v in row[:n])
                and row[n] != 0
            ):
                raise ValueError("Inconsistent system")

        target_idx = indexes[target]

        if target_idx not in pivots:
            raise ValueError("Target is underdetermined")

        row_idx = pivots.index(target_idx)
        target_row = matrix[row_idx]

        free_vars = set(range(n)) - set(pivots)

        dependencies = {
            names[i]: target_row[i]
            for i in free_vars
            if target_row[i] != 0
        }

        if dependencies:
            raise ValueError(
                f"Target depends on free variables: {dependencies}"
            )

        results.append(target_row[n])

    return tuple(results)


def part1(data: str):
    ins = parse(data)
    obj_map = place_objects(ins, "SHOVEL")

    return obj_map["SHOVEL"]


def part2(data: str):
    return gauss(data, "X")
