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


# round = 12
# assert cross("CW", 1, 5, "CW", 2, 1) == 1
# assert cross("CW", 2, 1, "CW", 1, 5) == 1
#
# assert cross("CW", 1, 3, "CW", 5, 1) == 0
# assert cross("CW", 5, 1, "CW", 1, 3) == 0
#
# assert cross("CW", 8, 7, "CW", 2, 1) == 1
# assert cross("CW", 2, 1, "CW", 8, 7) == 1
#
# assert cross("CW", 8, 4, "CW", 2, 1) == 0
# assert cross("CW", 2, 1, "CW", 8, 4) == 0
#
# assert cross("CCW", 5, -5, "CCW", 4, -1) == 1
# assert cross("CCW", 4, -1, "CCW", 5, -5) == 1
#
# assert cross("CCW", 5, -1, "CCW", 4, -1) == 0
# assert cross("CCW", 4, -1, "CCW", 5, -1) == 0
#
# assert cross("CCW", 5, -8, "CCW", 2, -1) == 1
# assert cross("CCW", 2, -1, "CCW", 5, -8) == 1
#
# assert cross("CCW", 5, -8, "CCW", 2, -3) == 1
# assert cross("CCW", 2, -3, "CCW", 5, -8) == 1
#
# assert cross("CW", 5, 4, "CCW", 8, -2) == 1
# assert cross("CW", 8, 2, "CCW", 5, -4) == 0
#
# assert cross("CW", 5, 4, "CCW", 11, -1) == 0
# assert cross("CW", 11, 1, "CCW", 5, -4) == 0
#
# assert cross("CW", 5, 7, "CCW", 2, -1) == 0
#
# assert cross("CW", 5, 8, "CCW", 2, -7) == 1

tp = 0
for offset in range(0, len(lines), 4):
    hands = [int(x) for x in lines[0 + offset].removeprefix("hands ").split(":")]
    dirs = lines[1 + offset].removeprefix("direction ").split(":")
    curs = [int(x) for x in lines[2 + offset].removeprefix("current ").split(":")]
    moves = [int(x) for x in lines[3 + offset].removeprefix("move ").split(":")]

    round = prod(hands)
    steps = [round // h for h in hands]
    scurs = [cur * steps[i] for i, cur in enumerate(curs)]

    start_state = scurs.copy()
    start_moves = moves.copy()
    start_clock = 0
    start_m = 0
    start_zeros = sum([1 for c in moves if c == 0])

    m = 0
    clock_t = 0

    # main loop per clock
    while sum(moves) > 0:
        if m > 0 and start_state == scurs:
            # advance
            m_diff = m - start_m
            # min except zeros
            min_moves = 1e40
            for i in range(3):
                if moves[i] > 0:
                    min_moves = min(min_moves, moves[i])

            skip_cycles = min_moves // m_diff
            m += m_diff * skip_cycles
            for i in range(3):
                moves[i] -= skip_cycles * (start_moves[i] - moves[i])
            clock_t += skip_cycles * (clock_t - start_clock)

        zeros = sum([1 for c in moves if c == 0])
        if zeros > start_zeros:
            # restart advance start if one dial stops
            start_state = scurs.copy()
            start_moves = moves.copy()
            start_clock = clock_t
            start_zeros = zeros
            start_m = m

        ncurs = []
        ms = []
        # advance dials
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

        # check compbos
        for i, j in [(0, 1), (0, 2), (1, 2)]:
            clock_t += cross(dirs[i], scurs[i], ms[i], dirs[j], scurs[j], ms[j])

        scurs = ncurs
        m += 1
    # print(f"Clock {1 + offset // 4} meetings {clock_t}")
    t += clock_t

print(f"{t}")
