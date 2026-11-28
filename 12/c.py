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


def split_blocks(b):
    left = set(b)

    splitted = set()
    while left:
        nb = set()
        nb.add(left.pop())

        while True:
            connecting = set()
            for r, c in nb:
                for rr, cc in left:
                    if abs(r - rr) + abs(c - cc) == 1:
                        connecting.add((rr, cc))
            if not connecting:
                break
            for c in connecting:
                nb.add(c)
                left.remove(c)

        splitted.add(frozenset(nb))
    return splitted


def print_block(b):
    minr = R
    maxr = 0
    minc = C
    maxc = 0
    for r, c in b:
        minr = min(minr, r)
        maxr = max(maxr, r)
        minc = min(minc, c)
        maxc = max(maxc, c)

    print(f"BLOCK: ({minr},{minc}) x ({maxr},{maxc})")
    print("-" * 25)
    for r in range(minr, maxr + 1):
        for c in range(minc, maxc + 1):
            if (r, c) in b:
                print("#", end="")
            else:
                print(".", end="")

        print()
    print("-" * 25)


def remove_vlines(b, minr, minc, maxr, maxc):
    l = 0
    nb = set(b.copy())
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
    return l, nb


def remove_hlines(b, minr, minc, maxr, maxc):
    l = 0
    nb = set(b.copy())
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
    return l, nb


def lines(b):
    # print_block(b)
    l = 0
    nb = set(b)
    minr = R
    maxr = 0
    minc = C
    maxc = 0
    for r, c in nb:
        minr = min(minr, r)
        maxr = max(maxr, r)
        minc = min(minc, c)
        maxc = max(maxc, c)

    if (
        (minr, minc) in nb
        and (minr, maxc) in nb
        and (maxr, minc) in nb
        and (maxr, maxc) in b
    ):
        hole = False
        for c in range(minc, maxc + 1):
            for r in range(minr, maxr + 1):
                if (r, c) not in nb:
                    hole = True
        if hole:
            hsp, nnb = remove_hlines(nb, minr, minc, maxr, maxc)
            splitted = split_blocks(nnb)
            assert len(splitted) == 2
            for sub in splitted:
                hsp += lines(sub)

            vsp, nnb = remove_vlines(nb, minr, minc, maxr, maxc)
            splitted = split_blocks(nnb)
            assert len(splitted) == 2
            for sub in splitted:
                vsp += lines(sub)

            l = min(hsp, vsp)
            # print(f"Donut shape {l=}")
            return l

        else:
            l += min(maxr - minr + 1, maxc - minc + 1)
            # print(f"Block shape {l=}")
            return l

    # print("L shape")

    # found = False
    if maxr - minr > maxc - minc:
        # vertical
        vl, nnb = remove_vlines(nb, minr, minc, maxr, maxc)
        l += vl

    else:
        # horizontal
        hl, nnb = remove_hlines(nb, minr, minc, maxr, maxc)
        l += hl

    if nnb:
        l += lines(nnb)
    return l


for r in range(R):
    for c in range(C):
        if G[r][c] == ".":
            continue
        if (r, c) in seen:
            continue

        # new block
        # print(f"found new block at {r=} {c=}")
        B.add(block(r, c))


for b in B:
    t += lines(b)

print(f"{t}")
