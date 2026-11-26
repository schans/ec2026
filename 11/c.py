#!/usr/bin/env pypy3

import fileinput

from collections import deque
from heapq import heappop, heappush
from copy import deepcopy
from itertools import permutations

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


def graph_ring(n: int):
    c = {}
    for i in range(n):
        c[i] = set()
        c[i].add((i - 1) % n)
        c[i].add((i + 1) % n)

        c[i].add((i - 2) % n)
        c[i].add((i + 2) % n)
        c[i].add((i - 3) % n)
        c[i].add((i + 3) % n)
    return c


def graph_added(n, ls: list[str]):
    c = {}
    for i in range(n):
        c[i] = set()
        c[i].add((i - 1) % n)
        c[i].add((i + 1) % n)

        c[i].add((i - 2) % n)
        c[i].add((i + 2) % n)
        c[i].add((i - 3) % n)
        c[i].add((i + 3) % n)
    for l in ls:
        f, t = (int(v) - 1 for v in l.split())
        # if t in c[f]:
        #     return None
        c[f].add(t)
        c[t].add(f)
    return c


def dijkstra_alt(start, end, g):
    q = [(0, start)]

    dist = {}
    prev = {}
    for p in range(N):
        dist[p] = 1000000000
        prev[p] = None
    dist[start] = 0

    while q:
        _, f = heappop(q)

        if f == end:
            return dist[f]

        for nf in g[f]:
            alt = dist[f] + 1
            if alt < dist[nf]:
                prev[nf] = f
                dist[nf] = alt
                heappush(q, (alt, nf))

    assert False, "lost"


def dijkstra(start, end, g):
    q = [(0, start)]
    seen = set()
    while q:
        d, f = heappop(q)

        if f == end:
            return d

        if f in seen:
            continue
        seen.add(f)

        for nf in g[f]:
            heappush(q, (d + 1, nf))

    assert False, "lost"


def calc_graph(g):
    t = 0
    for f in range(N):
        for d in range(f, N):
            t += dijkstra(f, d, g)
    return 2 * t


g = graph_ring(N)
rc = calc_graph(g)
check = 0
for d in range(N):
    check += dijkstra(0, d, g)
assert check * N == rc

extra = 4
sep = N // (extra * 2)

mtc = 10000000000000
for start in range(sep):
    seen = set()
    points = [p for p in range(start, N, sep)]
    for perm in permutations(points):
        # dedup
        perm_sets = set()
        for k in range(0, 8, 2):
            perm_sets.add(tuple(sorted([perm[k], perm[k + 1]])))
        froz = frozenset(perm_sets)
        if froz in seen:
            continue
        seen.add(froz)

        # calc
        nl = lines[1:]
        for ts, te in perm_sets:
            tstr = f"{ts + 1} {te + 1}"
            nl.append(tstr)

        tg = graph_added(N, nl)
        if tg != None:
            tc = calc_graph(tg)
            mtc = min(mtc, tc)


print(f"{rc - mtc}")
