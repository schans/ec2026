#!/usr/bin/env pypy3

import fileinput

from collections import deque
from heapq import heappop, heappush

# counters
t = 0

P = {}

lines = []
for line in fileinput.input():
    l = line.strip()
    if not l:
        continue
    lines.append(l)

N = int(lines[0].removeprefix("portals: "))


def ring_score(n):
    x = n // 2
    t = x * x - x
    x += 1
    t += x * x - x
    t //= 2
    t *= n
    return t


def graph(n: int, ls: list[str]):
    c = {}
    for i in range(n):
        c[i] = set()
        c[i].add((i - 1) % n)
        c[i].add((i + 1) % n)
    for l in ls:
        f, t = (int(v) - 1 for v in l.split())
        c[f].add(t)
        c[t].add(f)
    return c


def dijkstra(start, end):
    q = [(0, start)]
    seen = set()
    while q:
        d, f = heappop(q)

        if f in seen:
            continue
        seen.add(f)

        if f == end:
            return d

        for nf in G[f]:
            heappush(q, (d + 1, nf))

    assert False, "lost"


M = ring_score(N)
G = graph(N, lines[1:])

for f in range(N):
    for d in range(N):
        t += dijkstra(f, d)

print(f"{M - t}")
