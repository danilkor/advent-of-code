from collections import deque

from aocd import get_data, submit
from aocd import puzzle

example_data = puzzle.examples[0].input_data
data = puzzle.input_data
answ = 0


def parse_data(d):
    lines = [list(l) for l in d.splitlines()]
    return lines

dirs = [(0,1),(0,-1),(-1,0),(1,0)]
# solve here # `s
pd = parse_data(data)
def djkstra(grid, sp):
    q = deque([sp])
    distances = {
        sp: 0
    }
    visited = set()
    spos = (-1,-1)
    while q:
        cp = q.pop()
        if cp in visited:
            continue
        visited.add(cp)
        for dir in dirs:
            np = tuple(map(sum,zip(cp,dir)))
            if grid[np[0]][np[1]] == "S":
                spos = np
            if grid[np[0]][np[1]] == "." or grid[np[0]][np[1]] == "S":
                if np in distances.keys():
                    if distances[cp] + 1 < distances[np]:
                        distances[np] = distances[cp] + 1
                else:
                    distances[np] = distances[cp] + 1
                q.append(np)
    return distances[spos]




def solve(pd):
    grids= []
    cgrid = []
    for line in pd:
        if len(line) < 2:
            grids.append(cgrid.copy())
            cgrid = []
            continue
        cgrid.append(line)
    grids.append(cgrid)
    answ = 1
    for grid in grids:
        starting_pos = []
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == "@":
                    starting_pos.append((i, j))
        print(starting_pos)
        answ *= sum([djkstra(grid,sp) for sp in starting_pos])
    return answ


answ = solve(pd)


print(answ)

puzzle.answer_a = answ    # `a to go to uncomment a
# puzzle.answer_b = answ
