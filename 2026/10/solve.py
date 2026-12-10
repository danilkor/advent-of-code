import bisect
import math
import random
from collections import deque

from aocd import get_data, submit
from aocd import puzzle
from queue import PriorityQueue

example_data = puzzle.examples[0].input_data
data = puzzle.input_data
answ = 0


#data = example_data
def parse_data(d):
    lines = [list(l) for l in d.splitlines()]
    return lines

dirs = [(0,1),(0,-1),(-1,0),(1,0)]
# solve here # `s
pd = parse_data(data)

# use it to calculate distance from each point to finish
def djkstra(grid, sp):
    q = deque([sp])
    distances = dict({
        sp: 0
    })
    visited = set()
    spos = (-1,-1)
    previous = dict()
    # euclidian
    while q:
        cp = q.pop()
        if cp in visited:
            continue
        visited.add(cp)
        for dir in dirs:
            np = (cp[0]+dir[0],cp[1]+dir[1])
            if grid[np[0]][np[1]] == "S":
                spos = np
            if grid[np[0]][np[1]] == "." or grid[np[0]][np[1]] == "@":
                if np in distances.keys():
                    if distances[cp] + 1 < distances[np]:
                        previous[np] = cp
                        distances[np] = distances[cp] + 1
                else:
                    distances[np] = distances[cp] + 1
                    previous[np] = cp
                q.append(np)

    # reconstruct a
    return distances

def print_grid(grid, robots):
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if (i,j) in robots:
                print("@", end="")
            else:
                print(grid[i][j], end="")
        print()

def solve_for_part(grid):
    starting_pos = []
    grids_info = dict()
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "S":
                grids_info.update(djkstra(grid, (i,j)))
            if grid[i][j] == "@":
                starting_pos.append((i,j))
                grid[i][j] = "."

    # do stuff now
    visited = set()
    q = PriorityQueue()
    q.put((0,[p for p in starting_pos], 0))
    while q:
        e = tuple(q.get())
        curh, positions, cost = e
        if frozenset(positions) in visited:
            continue
        visited.add(frozenset(positions))
        #print_grid(grid,positions)
        all_s = True
        for p in positions:
            if grid[p[0]][p[1]] != "S":
                all_s = False
                break

        if all_s:
            return cost
        for dir in dirs:
            new_pos = []
            for p in positions:
                nc = (p[0] + dir[0], p[1] + dir[1])
                if grid[nc[0]][nc[1]] == "." or grid[nc[0]][nc[1]] == "S":
                    new_pos.append(nc)
                else:
                    new_pos.append(p)
            q.put((max([grids_info[a] for a in new_pos])+cost+1,new_pos, cost + 1))


    raise "Welp"


    return 0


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
        s = solve_for_part(grid)
        answ *= s
        print(s)
        print()
    return answ


answ = solve(pd)


print(answ)

# puzzle.answer_a = answ    # `a to go to uncomment a
# puzzle.answer_b = answ
