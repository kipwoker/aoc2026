
"""Day 09 — Advent of Code 2026.

Puzzle: https://adventofcode.com/2026/day/9
"""

EXAMPLE = """\
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""

EXAMPLE_PART1 = 1853455
EXAMPLE_PART2 = None


PIPES = {'-', '|', 'F', '7', 'J', 'L'}

COSTS = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

PIPE_RELS = {
    '|': [(-1, 0), (1, 0)],
    '-': [(0, -1), (0, 1)],
    'F': [(1, 0), (0, 1)],
    '7': [(1, 0), (0, -1)],
    'L': [(-1, 0), (0, 1)],
    'J': [(-1, 0), (0, -1)],
}

DIRECTIONS = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1),
]


def parse(data: str) -> list:
    return [list(row) for row in data.splitlines()]


def print_grid(grid: list):
    for row in grid:
        print(''.join(row))


def get_neighbors(y: int, x: int, m: int, n: int):
    for dy, dx in DIRECTIONS:
        ny, nx = y + dy, x + dx

        if 0 <= ny < m and 0 <= nx < n:
            yield ny, nx


def get_candidates(grid: list, y: int, x: int, m: int, n: int) -> set | None:
    if grid[y][x] != '.':
        return None

    banned = set()

    if y == 0:
        banned.update({'|', 'J', 'L'})

    if y == m - 1:
        banned.update({'|', 'F', '7'})

    if x == 0:
        banned.update({'-', 'J', '7'})

    if x == n - 1:
        banned.update({'-', 'F', 'L'})

    if y > 0:
        top = grid[y - 1][x]

        if top in {'#', '-', 'J', 'L'}:
            banned.update({'|', 'J', 'L'})

        if top in {'|', 'F', '7'}:
            banned.update({'-', 'F', '7'})

    if y < m - 1:
        bottom = grid[y + 1][x]

        if bottom in {'#', '-', 'F', '7'}:
            banned.update({'|', 'F', '7'})

        if bottom in {'|', 'J', 'L'}:
            banned.update({'-', 'J', 'L'})

    if x > 0:
        left = grid[y][x - 1]

        if left in {'#', '|', 'J', '7'}:
            banned.update({'-', 'J', '7'})

        if left in {'-', 'F', 'L'}:
            banned.update({'|', 'F', 'L'})

    if x < n - 1:
        right = grid[y][x + 1]

        if right in {'#', '|', 'F', 'L'}:
            banned.update({'-', 'F', 'L'})

        if right in {'-', 'J', '7'}:
            banned.update({'|', 'J', '7'})

    candidates = PIPES - banned

    if len(candidates) > 0:
        return candidates

    return None


def calc_cost(grid: list) -> int:
    total = 0

    for y, row in enumerate(grid):
        for x, pipe in enumerate(row):
            if pipe in COSTS:
                position_factor = 1 + y + x * 1000
                total += position_factor * COSTS[pipe]

    return total


def apply_local_constraints(grid: list, m: int, n: int):
    changed = True

    while changed:
        changed = False

        for y in range(m):
            for x in range(n):
                if grid[y][x] != '.':
                    continue

                candidates = get_candidates(grid, y, x, m, n)

                if len(candidates) == 1:
                    grid[y][x] = candidates.pop()
                    changed = True

def apply_global_constraints(grid: list, m: int, n: int):
    total = sum(
        cell != '#'
        for row in grid
        for cell in row
    )

    changed = True

    while changed:
        changed = False

        for y in range(m):
            for x in range(n):
                if grid[y][x] != '.':
                    continue

                candidates = get_candidates(grid, y, x, m, n)

                global_candidates = set()
                for pipe in candidates:
                    if is_valid(grid, y, x, pipe, m, n, total):
                        global_candidates.add(pipe)

                candidates = global_candidates

                if len(candidates) == 1:
                    grid[y][x] = candidates.pop()
                    changed = True


def has_loop(grid: list, y: int, x: int):
    visited = set()

    c = (y,x)
    prev = None

    while c is not None and c not in visited:
        cy, cx = c

        if grid[cy][cx] == '.':
            break

        visited.add(c)

        connections = PIPE_RELS[grid[cy][cx]]

        nxt = None
        for dy, dx in connections:
            candidate = (cy + dy, cx + dx)

            if candidate != prev:
                nxt = candidate
                break

        prev, c = c, nxt

    return c == (y, x), len(visited)


def is_isolated(
    grid: list,
    y: int,
    x: int,
    m: int,
    n: int,
):
    visited = set()
    stack = [(y, x)]

    while stack:
        cy, cx = stack.pop()

        if (cy, cx) in visited:
            continue

        if not (0 <= cy < m and 0 <= cx < n):
            continue

        if grid[cy][cx] != '.':
            continue

        visited.add((cy, cx))

        for dy, dx in DIRECTIONS:
            stack.append((cy + dy, cx + dx))

    return all(
        not get_candidates(grid, cy, cx, m, n)
        for cy, cx in visited
    )


def is_valid(
    grid: list,
    y: int,
    x: int,
    pipe: str,
    m: int,
    n: int,
    total: int,
) -> bool:
    grid[y][x] = pipe

    try:
        for dy, dx in PIPE_RELS[pipe]:
            ny, nx = y + dy, x + dx

            if grid[ny][nx] != '.':
                continue

            candidates = get_candidates(grid, ny, nx, m, n)

            if candidates is not None and len(candidates) == 1:
                grid[ny][nx] = candidates.pop()

                try:
                    is_loop, loop_length = has_loop(
                        grid, y, x
                    )

                    if is_loop and loop_length < total:
                        return False

                finally:
                    grid[ny][nx] = '.'

        for dy, dx in DIRECTIONS:
            ny, nx = y + dy, x + dx

            if 0 <= ny < m and 0 <= nx < n:
                if grid[ny][nx] == '.':
                    if is_isolated(
                        grid, ny, nx, m, n
                    ):
                        return False

        return True

    finally:
        grid[y][x] = '.'


def part1(data: str) -> int:
    grid = parse(data)
    m, n = len(grid), len(grid[0])

    apply_local_constraints(grid, m, n)

    return calc_cost(grid)


def part2(data: str) -> int:
    grid = parse(data)
    m, n = len(grid), len(grid[0])

    apply_local_constraints(grid, m, n)
    apply_global_constraints(grid, m, n)

    # print_grid(grid)

    return calc_cost(grid)
