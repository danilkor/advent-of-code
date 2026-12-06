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
    test_grid = grid
    for a in range(4):
        test_grid = list(zip(*test_grid[::-1]))
        for b in range(2):
            for l in range(len(grid)):
                test_grid[l] = list(reversed(test_grid[l]))
            diff = [0,0]
            diff2 = [0,0]
            diff3 = [0,0]
            for a in range(len(test_grid)):
                for b in range(len(test_grid)):
                    if test_grid[a][b] == 2026:
                        print("2026 i = ", (b,a))
                    if test_grid[a][b] == 1:
                        diff[0] = 47-a
                        diff[1] = 30-b
                    if test_grid[a][b] == 2:
                        diff2[0] = 29-a
                        diff2[1] = 59-b
                    if test_grid[a][b] == 3:
                        diff3[0] = 56-a
                        diff3[1] = 35-b
            if diff == diff2 and diff2 == diff3:
                for a in range(len(test_grid)):
                    for b in range(len(test_grid)):
                        if test_grid[a][b] == 2026:
                            return f"{a+diff[0]},{b+diff[1]}"



answ = solve(pd)


print(answ)

#puzzle.answer_a = answ    # `a to go to uncomment a
puzzle.answer_b = answ
