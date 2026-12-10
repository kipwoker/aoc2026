"""Day 10 — Advent of Code 2026.

Puzzle: https://adventofcode.com/2026/day/10
"""
from __future__ import annotations
from collections import deque
import heapq

#: The small sample from the puzzle statement. Keep the newline at the end.
EXAMPLE = """\
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""

#: Expected answers for EXAMPLE. Leave as None to skip that check.
EXAMPLE_PART1 = 48384
EXAMPLE_PART2 = 11424

def parse(data: str):
    return [
        [list(x) for x in block.splitlines()]
        for block in data.split("\n\n")
    ]

def find_start_and_end_points(grid):
    m,n = len(grid), len(grid[0])

    robots = []
    shelters = []
    for y in range(m):
        for x in range(n):
            if grid[y][x] == '@':
                robots.append((y, x))
            elif grid[y][x] == 'S':
                shelters.append((y, x))

    result = []
    used = set()
    for ry,rx in robots:
        closest_shelter_distance = 1000000
        closest_shelter = shelters[0]
        for sy,sx in shelters:
            if (sy,sx) in used:
                continue

            distance = abs(ry - sy) + abs(rx - sx)
            if distance < closest_shelter_distance:
                closest_shelter_distance = distance
                closest_shelter = (sy, sx)

        result.append(((ry,rx), closest_shelter))
        used.add(closest_shelter)

    return result

def search_shortest_path(grid, start, end):
    m,n = len(grid), len(grid[0])

    q = deque()
    q.append((0, start))

    visited = set()

    while len(q) > 0:
        dist, pos = q.popleft()
        if pos == end:
            return dist

        if pos in visited:
            continue

        visited.add(pos)

        py,px = pos

        potential_paths = [
            (dy + py, dx + px)
            for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]
        ]

        available_paths = [
            (y, x)
            for y, x in potential_paths
            if 0 <= y < m and 0 <= x < n and grid[y][x] in '.S'
        ]

        for next in available_paths:
            q.append((dist + 1, next))

    return -1

def move_robots(grid, state, direction):
    m, n = len(grid), len(grid[0])
    dy, dx = direction

    result = []

    for y, x in state:
        ny, nx = y + dy, x + dx

        if (0 <= ny < m and 0 <= nx < n and grid[ny][nx] in '.S@'):
            result.append((ny, nx))
        else:
            result.append((y, x))

    return tuple(result)

def search_shortest_path_for_all(grid):
    m, n = len(grid), len(grid[0])

    points = find_start_and_end_points(grid)

    start = tuple(robot for robot, _ in points)
    goals = tuple(shelter for _, shelter in points)

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1),
    ]

    distances = []

    for shelter in goals:
        dist = {shelter: 0}
        queue = deque([shelter])

        while queue:
            y, x = queue.popleft()

            for dy, dx in directions:
                ny, nx = y + dy, x + dx
                pos = (ny, nx)

                if (0 <= ny < m and 0 <= nx < n and grid[ny][nx] in '.S@' and pos not in dist):
                    dist[pos] = dist[(y, x)] + 1
                    queue.append(pos)

        distances.append(dist)

    def get_max_dist(state):
        return max(
            distances[i].get(pos, 1000000)
            for i, pos in enumerate(state)
        )

    queue = [(get_max_dist(start), 0, start)]
    best_dist = {start: 0}

    while queue:
        _, cost, state = heapq.heappop(queue)

        if cost != best_dist.get(state):
            continue

        if state == goals:
            return cost

        for direction in directions:
            next_state = move_robots(grid, state, direction)
            next_cost = cost + 1

            if next_cost >= best_dist.get(next_state, 1000000):
                continue

            best_dist[next_state] = next_cost
            priority = next_cost + get_max_dist(next_state)

            heapq.heappush(queue, (priority, next_cost, next_state))

    return -1

def part1(data: str):
    blocks = parse(data)
    result = 1
    for grid in blocks:
        points = find_start_and_end_points(grid)
        total = 0
        for start, end in points:
            cost = search_shortest_path(grid, start, end)
            total += cost

        result *= total

    return result


def part2(data: str):
    blocks = parse(data)

    result = 1

    for grid in blocks:
        cost = search_shortest_path_for_all(grid)
        print("Cost", cost)
        result *= cost

    return result
