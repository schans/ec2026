#!/usr/bin/env pypy3

import fileinput

# counters
t = 0

G = []
for line in fileinput.input():
    l = line.strip()
    if not l:
        continue
    G.append(list(l))

R = len(G)
C = len(G[0])

seen = set()
for r in range(R):
    for c in range(C):
        for dr, dc in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            rr, cc = r + dr, c + dc
            if 0 <= rr < R and 0 <= cc < C:
                if G[r][c] != G[rr][cc]:
                    t += 1
            else:
                t += 2

print(f"{t // 2}")
