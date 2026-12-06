import math
from collections import deque
from aocd import get_data, submit
from aocd import puzzle
example_data = puzzle.examples[0].input_data
data = puzzle.input_data
answ = 0


def parse_data(d):
    lines = d.splitlines()
    return lines

# solve here # `s
pd = parse_data(data)
def solve(pd):
    connections = dict()
    for l in pd:
        connections[int(l.split("-")[0])] = [int(a) for a in l.split("-")[1].split(",")]
    new_con = connections.copy()
    for a,b in connections.items():
        for c in b:
            if c not in new_con.keys():
                new_con[c] = []
            new_con[c].append(a)
    for a in new_con.keys():
        new_con[a] = list(set(new_con[a]))
    # building grid
    grid = [[0 for b in range(int(math.sqrt(len(new_con))))] for a in range(int(math.sqrt(len(new_con))))]
    print(len(grid))
    q = deque()
    for k,v in new_con.items():
        if len(v) == 2:
            q.append(k)
            grid[0][0] = k
            break
    visited = set()
    ci = 1
    while q:
        step = q.popleft()
        visited.add(step)
        for v in new_con[step]:
            if len(new_con[v]) == 3 and v not in visited:
                q.append(v)
                grid[0][ci] = v
                ci+=1
                break
            if len(new_con[v]) == 2 and v not in visited:
                grid[0][ci] = v
                visited.add(v)
                q.clear()

    for a in range(len(grid[0])):
        q.append((grid[0][a], 0, a))

    while q:
        step = q.popleft()
        visited.add(step[0])
        if (step[1]+1) >= len(grid):
            continue
        for v in new_con[step[0]]:
            if v not in visited:
                if step[1]>0 and step[2]+1<len(grid):
                    diag_topright = grid[step[1]-1][step[2]+1]
                    if v in new_con[diag_topright]:
                        continue
                grid[step[1]+1][step[2]] = v
                q.append((v,step[1]+1, step[2]))
                break

    print()
    return grid[len(grid)//2][len(grid)//2]




answ = solve(pd)


print(answ)

puzzle.answer_a = answ    # `a to go to uncomment a
# puzzle.answer_b = answ
