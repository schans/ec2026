#!/usr/bin/env pypy3

import fileinput

# counters
t = 0

G = []
B = set()

for line in fileinput.input():
    l = line.strip()
    if not l:
        continue
    G.append(list(l))

R = len(G)
C = len(G[1])

seen = set()
for r in range(R):
    for c in range(C):
        if G[r][c] == ".":
            continue
        if (r, c) in seen:
            continue

        # new block
        w, h = 0, 0
        for rr in range(r, R):
            if G[rr][c] == ".":
                break
            w = 0
            for cc in range(c, C):
                if G[rr][cc] == ".":
                    break
                seen.add((rr, cc))
                w += 1
            h += 1

        B.add((r, c, w, h))


for r, c, w, h in B:
    t += min(w, h)

print(f"{t}")
