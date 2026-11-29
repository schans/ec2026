#!/usr/bin/env pypy3

import fileinput
from math import prod

# counters
t = 0

lines = []
for line in fileinput.input():
    l = line.strip()
    if not l:
        continue
    lines.append(l)

hands = [int(x) for x in lines[0].removeprefix("hands ").split(":")]
dirs = lines[1].removeprefix("direction ").split(":")
curs = [int(x) for x in lines[2].removeprefix("current ").split(":")]
moves = [int(x) for x in lines[3].removeprefix("move ").split(":")]

round = prod(hands)
steps = [round // h for h in hands]
scurs = [cur * steps[i] for i, cur in enumerate(curs)]


def cross(d1, s1, m1, d2, s2, m2):
    if m1 == m2 == 0:
        return 0
    if s1 == s2:
        return 0
    if (s1 + m1) % round == (s2 + m2) % round:
        return 1

    if d1 == d2 == "CW":
        if m1 > m2:
            # 1 chasing 2
            dist = (s2 - s1) % round + m2
            if m1 >= dist:
                return 1
        else:
            # 2 chasing 1
            dist = (s1 - s2) % round + m1
            if m2 >= dist:
                return 1
    if d1 == d2 == "CCW":
        if m1 < m2:
            # 1 chasing 2
            dist = (s1 - s2) % round - m2
            if abs(m1) >= dist:
                return 1
        else:
            # 2 chasing 1
            dist = (s2 - s1) % round - m1
            if abs(m2) >= dist:
                return 1

    if d1 == "CW" and d2 == "CCW":
        dist = (s2 - s1) % round
        if dist <= m1 - m2:
            return 1

    if d1 == "CCW" and d2 == "CW":
        dist = (s1 - s2) % round
        if dist <= m2 - m1:
            return 1

    return 0


for m in range(max(moves)):
    ncurs = []
    ms = []
    for i, cur in enumerate(scurs):
        if moves[i] == 0:
            ncurs.append(cur)
            ms.append(0)
            continue
        moves[i] -= 1
        if dirs[i] == "CW":
            ncurs.append((cur + steps[i]) % round)
            ms.append(steps[i])
        else:
            ncurs.append((cur - steps[i]) % round)
            ms.append(-steps[i])

    # check combos
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        t += cross(dirs[i], scurs[i], ms[i], dirs[j], scurs[j], ms[j])
    scurs = ncurs

print(f"{t}")
