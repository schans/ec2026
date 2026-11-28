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


def block(r, c):
    b = set()

    q = [(r, c)]

    while q:
        r, c = q.pop()

        if (r, c) in seen:
            continue
        seen.add((r, c))
        if (r, c) in b:
            continue
        b.add((r, c))
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            rr, cc = r + dr, c + dc
            if 0 <= rr < R and 0 <= cc < C and G[rr][cc] == "#":
                q.append((rr, cc))

    return frozenset(b)


def lines(b):
    l = 0
    nb = set(b)
    while nb:
        minr = R
        maxr = 0
        minc = C
        maxc = 0
        for r, c in nb:
            minr = min(minr, r)
            maxr = max(maxr, r)
            minc = min(minc, c)
            maxc = max(maxc, c)

        found = False
        if maxr - minr > maxc - minc:
            # vertical
            for c in range(minc, maxc + 1):
                found = True
                for r in range(minr, maxr + 1):
                    if (r, c) not in nb:
                        found = False
                        break
                if found:
                    l += 1
                    for r in range(minr, maxr + 1):
                        nb.remove((r, c))
                    break

        else:
            # horizontal
            for r in range(minr, maxr + 1):
                found = True
                for c in range(minc, maxc + 1):
                    if (r, c) not in nb:
                        found = False
                        break
                if found:
                    l += 1
                    for c in range(minc, maxc + 1):
                        nb.remove((r, c))
                    break
        assert found, f"no line found {nb=}"
    return l


for r in range(R):
    for c in range(C):
        if G[r][c] == ".":
            continue
        if (r, c) in seen:
            continue

        # new block
        B.add(block(r, c))


for b in B:
    t += lines(b)

print(f"{t}")
