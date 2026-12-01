#!/usr/bin/env pypy3

import fileinput

from collections import deque
from heapq import heappop, heappush

# counters
t = 0

G = []
P = set()
for line in fileinput.input():
    l = line.strip()
    if not l:
        continue
    G.append(list(l))
    P |= set(l)

R = len(G)
C = len(G[0])


cache = {}
best = 1000000


def calc(edges, nb_cnt, left, conns):
    key = frozenset(left)
    if key in cache:
        return cache[key]

    i = 1
    cnt = 0
    while True:
        found = set()
        for f in left:
            if f in edges and edges[f] == i:
                found.add(f)
                conns.add(f)
                cnt += i
            else:
                for t in conns:
                    if f == t or f in found:
                        continue
                    if nb_cnt[(f, t)] == i:
                        found.add(f)
                        cnt += i
                        break
            if found:
                cache[key] = (cnt, found, conns)
                return cnt, found, conns
        i += 1


def minimal(b, conn1, conn2):

    cnt = 0
    conns = set()
    edges = {}
    nb_cnt = {}
    all = set(b.keys())

    # add edge starts
    for f in all:
        nc = 0
        for neigh in b[f]:
            if neigh == None:
                nc += 1
        if nc:
            edges[f] = nc

        for t in all:
            nb_cnt[(f, t)] = 0
            for neigh in b[f]:
                if neigh == t:
                    nb_cnt[(f, t)] += 1

    for pre_conn in [conn1, conn2]:
        conns.add(pre_conn)
        for neigh in b[pre_conn]:
            if neigh:
                conns.add(neigh)

    left = all - conns
    while True:
        extra_cnt, found, conns = calc(edges, nb_cnt, left, conns)
        assert len(found) == 1

        if found:
            cnt += extra_cnt
            left = left - found
            conns |= found

            if cnt > best:
                return 1000000

        if len(left) == 0:
            assert conns == all
            return cnt

    assert False


def get_blocks():
    b = {}
    for r in range(R):
        for c in range(C):
            if G[r][c] not in b:
                b[G[r][c]] = []
            for dr, dc in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                rr, cc = r + dr, c + dc

                if 0 <= rr < R and 0 <= cc < C:
                    if G[r][c] != G[rr][cc]:
                        b[G[r][c]].append(G[rr][cc])
                else:
                    b[G[r][c]].append(None)
    return b


b = get_blocks()
res = set()
seen = set()
for r1 in P:
    for r2 in P:
        if r1 == r2:
            continue
        if (r1, r2) in seen:
            continue
        seen.add((r1, r2))
        seen.add((r2, r1))
        res.add(minimal(b, r1, r2))
        best = min(res)

t = min(res)

print(f"{t}")
