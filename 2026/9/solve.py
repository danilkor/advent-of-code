from copy import deepcopy

from aocd import get_data, submit
from aocd import puzzle
example_data = puzzle.examples[0].input_data
data = puzzle.input_data
data = example_data
answ = 0
def parse_data(d):
    lines = [list(a) for a in d.splitlines()]
    return lines
c_info = {
    "F": (0,1,1,0),
    "7": (0,0,1,1),
    "L": (1,1,0,0),
    "J": (1,0,0,1),
    "|": (1,0,1,0),
    "-": (0,1,0,1),
    "#": (0,0,0,0),
    ".": (2,2,2,2)
}

# solve here # `s
grid = parse_data(data)

# solve part 1
def solve(grid):
    any_deduceable = True
    price = 0
    price_list = {
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
        "|": 2,
        "-": 3
    }
    while any_deduceable:
        any_deduceable = False
        for li in range(len(grid)):
            line = grid[li]
            for ci in range(len(line)):
                c = line[ci]
                if c != ".":
                    continue
                must_connections = [False] * 4
                pc = [True] * 4 # up right down left
                if li - 1 < 0:
                    pc[0] = False
                else:
                    cu = grid[li-1][ci]
                    inf = c_info[cu]
                    if inf[2] == 1:
                        must_connections[0] = True
                        pc[0] = False
                    elif inf[2] == 0:
                        pc[0] = False
                if li + 1 >= len(grid):
                    pc[2] = False
                else:
                    cu = grid[li+1][ci]
                    inf = c_info[cu]
                    if inf[0] == 1:
                        must_connections[2] = True
                        pc[2] = False
                    elif inf[0] == 0:
                        pc[2] = False
                if ci - 1 < 0:
                    pc[3] = False
                else:
                    cu = grid[li][ci-1]
                    inf = c_info[cu]
                    if inf[1] == 1:
                        must_connections[3] = True
                        pc[3] = False
                    elif inf[1] == 0:
                        pc[3] = False
                if ci + 1 >= len(line):
                    pc[1] = False
                else:
                    cu = grid[li][ci+1]
                    inf = c_info[cu]
                    if inf[3] == 1:
                        must_connections[1] = True
                        pc[1] = False
                    elif inf[3] == 0:
                        pc[1] = False

                if sum(must_connections) + sum(pc) < 2:
                    print("WTF")
                if sum(must_connections) + sum(pc) == 2:
                    any_deduceable = True
                    conn_list = [False]*4
                    for i in range(4):
                        if must_connections[i] or pc[i]:
                            conn_list[i] = True
                    for c,info in c_info.items():
                        passt = True
                        for i in range(4):
                            if not (bool(info[i] > 0) == conn_list[i]):
                                passt = False
                                break
                        if passt:
                            grid[li][ci] = c
                if sum(must_connections) == 2 and sum(pc) + sum(must_connections) != 2:
                    any_deduceable = True
                    conn_list = [False]*4
                    for i in range(4):
                        if must_connections[i]:
                            conn_list[i] = True
                    for c,info in c_info.items():
                        passt = True
                        for i in range(4):
                            if not (bool(info[i] > 0) == conn_list[i]):
                                passt = False
                                break
                        if passt:
                            grid[li][ci] = c

    # now we start part2 :0
    def p(cf, li, ci, grid, visited):
        c = grid[li][ci]
        visited.add((li, ci))
        dirs = c_info[c]
        from_connection = [False] * 4
        if cf[0] - li == -1 and cf[1] - ci == 0: from_connection[0] = True
        if cf[0] - li == 1 and cf[1] - ci == 0: from_connection[2] = True
        if cf[0] - li == 0 and cf[1] - ci == -1: from_connection[3] = True
        if cf[0] - li == 0 and cf[1] - ci == 1: from_connection[1] = True
        if sum(from_connection) > 1:
            print("WAS")
        if c != ".":
            if c == "#":
                pass
            for i in range(len(dirs)):
                if dirs[i] == 1 and from_connection[i] == False:
                    res = False
                    if i == 0 and (li-1, ci) not in visited:
                        res = p((li,ci), li-1, ci,grid, visited)
                    if i == 1 and (li, ci+1) not in visited:
                        res = p((li,ci), li, ci+1,grid, visited)
                    if i == 2 and (li+1, ci) not in visited:
                        res = p((li,ci), li+1, ci,grid, visited)
                    if i == 3 and (li, ci-1) not in visited:
                        res = p((li,ci), li, ci-1,grid, visited)
                    print()
                    return res

        must_connections = [False] * 4
        pc = [True] * 4  # up right down left
        if li - 1 < 0:
            pc[0] = False
        else:
            cu = grid[li - 1][ci]
            inf = c_info[cu]
            if inf[2] == 1:
                must_connections[0] = True
                pc[0] = False
            elif inf[2] == 0:
                pc[0] = False
        if li + 1 >= len(grid):
            pc[2] = False
        else:
            cu = grid[li + 1][ci]
            inf = c_info[cu]
            if inf[0] == 1:
                must_connections[2] = True
                pc[2] = False
            elif inf[0] == 0:
                pc[2] = False
        if ci - 1 < 0:
            pc[3] = False
        else:
            cu = grid[li][ci - 1]
            inf = c_info[cu]
            if inf[1] == 1:
                must_connections[3] = True
                pc[3] = False
            elif inf[1] == 0:
                pc[3] = False
        if ci + 1 >= len(line):
            pc[1] = False
        else:
            cu = grid[li][ci + 1]
            inf = c_info[cu]
            if inf[3] == 1:
                must_connections[1] = True
                pc[1] = False
            elif inf[3] == 0:
                pc[1] = False
        if sum(must_connections) == 2:
            pc = must_connections
        for i in range(4):
            if must_connections[i]:
                pc[i] = True
        if len(visited) == len(grid)*len(grid[0]):
            #check if all filled:
            for i in range(len(grid)):
                for j in range(len(grid[i])):
                    if grid[i][j] == ".":
                        visited.remove((li,ci))
                        return False
            print("DONE")
            return True
        for i in range(4):
            if dirs[i] > 0:
                # if coming from here
                if from_connection[i] or pc[i] == False:
                    continue
                cur_conns = from_connection.copy()
                cur_conns[i] = True


                ctemp = False
                for c1, info in c_info.items():
                    passt = True
                    for i in range(4):
                        if not (bool(info[i] > 0) == cur_conns[i]):
                            passt = False
                            break
                    if passt:
                        ctemp = c1
                        break
                if not ctemp:
                    print("ERORORORORO")
                    visited.remove((li,ci))
                    return False
                grid[li][ci] = ctemp

                # check where i can go
                res = False
                if li + 1 < len(grid):
                    if (li+1, ci) not in visited and cur_conns[2]:
                        res = p((li,ci), li+1,ci, grid, visited)
                if li - 1 >= 0:
                    if (li-1, ci) not in visited and cur_conns[0]:
                        res = p((li,ci), li-1,ci, grid, visited)
                if ci - 1 >= 0:
                    if (li, ci-1) not in visited and cur_conns[3]:
                        res = p((li,ci), li,ci-1, grid, visited)
                if ci + 1 >= 0:
                    if (li, ci+1) not in visited and cur_conns[1]:
                        res = p((li,ci), li,ci+1, grid, visited)
                if res:
                    return True
        grid[li][ci] = c
        visited.remove((li,ci))
        return False
    visited = set()
    print(p((-10,-10),0,0,grid,visited))






    for li in range(len(grid)):
        for ci in range(len(grid[li])):
            c = grid[li][ci]
            if c not in price_list.keys():
                continue
            factor = 1 + li + ci * 1000
            price += factor * price_list[c]
    print()
    return price








answ = solve(grid)

print(answ)

# puzzle.answer_a = answ    # `a to go to uncomment a
# puzzle.answer_b = answ
