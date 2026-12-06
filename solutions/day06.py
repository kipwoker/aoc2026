"""Day 06 — Advent of Code 2026.

Puzzle: https://adventofcode.com/2026/day/6
"""
from __future__ import annotations
from collections import deque

#: The small sample from the puzzle statement. Keep the newline at the end.
EXAMPLE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

#: Expected answers for EXAMPLE. Leave as None to skip that check.
EXAMPLE_PART1 = 6
EXAMPLE_PART2 = None

def parse(data: str) -> dict:
    lines = data.splitlines()
    edges = dict()
    for line in lines:
        [source, destination_set] = line.split('-')
        destinations = destination_set.split(',')
        for dest in destinations:
            if source not in edges:
                edges[source] = []
            if dest not in edges:
                edges[dest] = []
            edges[source].append(dest)
            edges[dest].append(source)

    return edges

def bfs(edges: dict, start: str) -> int:
    visited = set()

    # (node, depth)
    q = deque()

    q.append((start, 0))

    max_depth = -1

    while len(q) > 0:
        node, depth = q.popleft()
        max_depth = max(depth, max_depth)

        if node in visited:
            continue

        visited.add(node)

        ds = edges.get(node, [])
        available_ds = [x for x in ds if x not in visited]
        for dest in available_ds:
            q.append((dest, depth + 1))

    return max_depth

def bfs2(edges: dict, start: str) -> dict:
    visited = {start: 0}
    q = deque([start])

    while q:
        node = q.popleft()
        depth = visited[node]

        for dest in edges[node]:
            if dest not in visited:
                visited[dest] = depth + 1
                q.append(dest)

    return visited

def get_coordinates(edges: dict):
    corners = [node for node, ds in edges.items() if len(ds) == 2]

    n = int(len(edges) ** 0.5)

    a = corners[0]

    distances = {
        corner: bfs2(edges, corner)
        for corner in corners
    }

    c = max(corners, key=lambda node: distances[a][node])

    b, d = [node for node in corners if node not in (a, c)]

    coordinates = {}

    for node in edges:
        da = distances[a][node]
        db = distances[b][node]
        dd = distances[d][node]

        x = (da - db + n - 1) // 2
        y = (da - dd + n - 1) // 2

        coordinates[node] = (x, y)

    return coordinates

def get_real_coordinates(grid_coords, known):
    a, b, c = known.keys()

    ax, ay = grid_coords[a]
    bx, by = grid_coords[b]
    cx, cy = grid_coords[c]

    aX, aY = known[a]
    bX, bY = known[b]
    cX, cY = known[c]

    det = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay)

    dx = ((bX - aX) * (cy - ay) - (cX - aX) * (by - ay)) / det
    dy = ((bY - aY) * (cy - ay) - (cY - aY) * (by - ay)) / det

    dx2 = ((cX - aX) * (bx - ax) - (bX - aX) * (cx - ax)) / det
    dy2 = ((cY - aY) * (bx - ax) - (bY - aY) * (cx - ax)) / det

    result = {}

    for node, (x, y) in grid_coords.items():
        rx = aX + dx * (x - ax) + dx2 * (y - ay)
        ry = aY + dy * (x - ax) + dy2 * (y - ay)

        result[node] = (rx, ry)

    return result

def get_known(edges: dict):
    # EXAMPLE keys count
    if len(edges.keys()) == 9:
        return  {
            "1": (11, 20),
            "2": (10, 22),
            "3": (12, 20),
        }

    return {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }

def get_target(edges: dict):
    # EXAMPLE keys count
    if len(edges.keys()) == 9:
        return "7"

    return "2026"

def part1(data: str):
    edges: dict = parse(data)

    min_depth = 1000000
    min_node = ""
    for node in edges.keys():
        depth = bfs(edges, node)
        if depth < min_depth:
            min_depth = depth
            min_node = node
    
    print("Min depth: ", min_depth)
    return min_node


def part2(data: str):
    edges: dict = parse(data)
    cs = get_coordinates(edges)
    rcs = get_real_coordinates(cs, get_known(edges))

    return rcs[get_target(edges)]
