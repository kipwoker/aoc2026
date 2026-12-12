"""Day 12 — Advent of Code 2026.

Puzzle: https://adventofcode.com/2026/day/12
"""
from __future__ import annotations

import heapq

#: The small sample from the puzzle statement. Keep the newline at the end.
EXAMPLE = """\
Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""

#: Expected answers for EXAMPLE. Leave as None to skip that check.
EXAMPLE_PART1 = 19472200
EXAMPLE_PART2 = None

DOORS = "UDLR"
STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def parse(data: str):
    rooms = {}
    text = data.replace("\r\n", "\n").replace("\r", "\n").strip()
    for block in text.split("\n\n\n"):
        header, names, walls = block.strip().split("\n\n")
        rooms[header.split('"')[1]] = (
            [row.strip() for row in names.splitlines()],
            [row.strip() for row in walls.splitlines()],
        )
    return rooms


def room_ports(walls):
    size = len(walls)
    mid = size // 2
    doors = {
        "U": (0, mid), 
        "D": (size - 1, mid), 
        "L": (mid, 0), 
        "R": (mid, size - 1)
    }
    ports = {}
    for start, origin in doors.items():
        dist = { origin: 0 }
        q = [origin]
        head = 0
        while head < len(q):
            r, c = q[head]
            head += 1
            for dr, dc in STEPS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < size and 0 <= nc < size and walls[nr][nc] == "." and (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    q.append((nr, nc))
        ports[start] = {other: dist.get(position) for other, position in doors.items()}
    return ports


def join(inner, grid, size):
    nodes = [
        (i, j, door) 
        for i in range(size) 
        for j in range(size) 
        for door in DOORS
    ]
    nodes_len = len(nodes)
    index = {node: i for i, node in enumerate(nodes)}
    adj = [[] for _ in nodes]
    for i in range(size):
        for j in range(size):
            ports = inner[grid[i][j]]
            for door in DOORS:
                a = index[(i, j, door)]
                for other, w in ports[door].items():
                    if w is not None and other != door:
                        adj[a].append((index[(i, j, other)], w))
            if j + 1 < size:
                a, b = index[(i, j, "R")], index[(i, j + 1, "L")]
                adj[a].append((b, 1))
                adj[b].append((a, 1))
            if i + 1 < size:
                a, b = index[(i, j, "D")], index[(i + 1, j, "U")]
                adj[a].append((b, 1))
                adj[b].append((a, 1))

    outer = {
        "L": (size // 2, 0, "L"),
        "R": (size // 2, size - 1, "R"),
        "U": (0, size // 2, "U"),
        "D": (size - 1, size // 2, "D"),
    }
    result = {}
    for start, node in outer.items():
        origin = index[node]
        dist = [None] * nodes_len
        dist[origin] = 0
        q = [(0, origin)]
        while q:
            d, u = heapq.heappop(q)
            if d > dist[u]:
                continue
            for v, w in adj[u]:
                if dist[v] is None or d + w < dist[v]:
                    dist[v] = d + w
                    heapq.heappush(q, (d + w, v))
        result[start] = {
            other: dist[index[place]] for other, place in outer.items()
        }
    return result


def solve(data: str, expansions: int):
    rooms = parse(data)
    size = len(rooms["T"][0])
    ports = {name: room_ports(walls) for name, (_, walls) in rooms.items()}
    for _ in range(1 + expansions):
        ports = {name: join(ports, names, size) for name, (names, _) in rooms.items()}
    return ports["T"]["L"]["R"]


def part1(data: str):
    return solve(data, 8)


def part2(data: str):
    return
