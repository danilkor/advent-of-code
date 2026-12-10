import sys
from collections import deque
from copy import deepcopy
from os import ctermid

from aocd import get_data, submit
from aocd import puzzle
example_data = puzzle.examples[0].input_data
data = puzzle.input_data
answ = 0

#data = example_data
#data = """..........
#.|.F..|...
#..|....-..
#...L.F-..J
#L...#...-.
#.....-...|
#..7#L..|..
#|.........
#..||..-.-.
#.........."""


sys.setrecursionlimit(100000)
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

price_list = {
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
    "|": 2,
    "-": 3
}


def calc_price(grid):
    price = 0
    for li in range(len(grid)):
        for ci in range(len(grid[li])):
            c = grid[li][ci]
            if c not in price_list.keys():
                continue
            factor = 1 + li + ci * 1000
            price += factor * price_list[c]
    return price


hashamount = 0
dotamount = 0
for l in grid:
    for c in l:
        if c == "#":
            hashamount += 1
        if c == ".":
            dotamount += 1
print(dotamount)
def print_Grid(grid):
    for line in grid:
        for c in line:
            print(c, end="")
        print()
# solve part 1
def solve(grid):
    any_deduceable = True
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

    for line in grid:
        for c in line:
            print(c, end="")
        print()




    # now we start part2 :0
    def sub_conn_find(grid, li, ci):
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
        return pc

    def sub_check_filled_grid(grid):
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == ".":
                    return False
        return True


    def sub_char_by_conn(cur_conns):
        for c1, info in c_info.items():
            passt = True
            for i in range(4):
                if not (bool(info[i] > 0) == cur_conns[i]):
                    passt = False
                    break
            if passt:
                return c1

    def sub_get_from_c(cf,li,ci):
        from_connection = [False] * 4
        if cf[0] - li == -1 and cf[1] - ci == 0: from_connection[0] = True
        if cf[0] - li == 1 and cf[1] - ci == 0: from_connection[2] = True
        if cf[0] - li == 0 and cf[1] - ci == -1: from_connection[3] = True
        if cf[0] - li == 0 and cf[1] - ci == 1: from_connection[1] = True
        return from_connection

    def check_if_possible(grid,li,ci):
        dot_positions = set()
        exits_amount = 0
        q = deque([(li,ci)])
        while q:
            cp = q.pop()
            if cp in dot_positions:
                continue
            dot_positions.add(cp)
            indexes_to_check = []
            before = exits_amount
            if cp[0] + 1 < len(grid):
                tli, tci = cp[0]+1, cp[1]
                indexes_to_check.append((tli,tci))
                if grid[tli][tci] in ["J","|","L"]:
                    exits_amount+=1
            if cp[0] - 1 >= 0:
                tli, tci = cp[0] - 1, cp[1]
                indexes_to_check.append((tli, tci))
                if grid[tli][tci] in ["F", "|", "7"]:
                    exits_amount += 1
            if cp[1] - 1 >= 0:
                tli, tci = cp[0], cp[1] - 1
                indexes_to_check.append((tli, tci))
                if grid[tli][tci] in ["L", "-", "F"]:
                    exits_amount += 1
            if cp[1] + 1 < len(grid[0]):
                tli, tci = cp[0], cp[1] + 1
                indexes_to_check.append((tli,tci))
                if grid[tli][tci] in ["J","-","7"]:
                    exits_amount+=1
            for ind in indexes_to_check:
                if grid[ind[0]][ind[1]] == ".":
                    if ind not in dot_positions:
                        q.append(ind)
        if exits_amount % 2 != 0:
            return False
        return True





    hashamount=0
    dotamount = 0
    for l in grid:
        for c in l:
            if c =="#":
                hashamount+=1
            if c == ".":
                dotamount+=1
        global pcalls
    pcalls = 0
    print(dotamount)
    global dots_max
    dots_max = dotamount
    def p(cf, li, ci, grid, visited, level = 0):
        global dots_max
        dotamount = 0
        for line in grid:
            for c in line:
                if c == ".":
                    dotamount += 1
        if dotamount < dots_max:
            print(dotamount)
            dots_max = dotamount
        global pcalls
        pcalls+=1
        c = grid[li][ci]
        visited.add((li, ci))
        dirs = c_info[c]
        from_connection=sub_get_from_c(cf,li,ci)

        #if sub_check_filled_grid(grid):
         #   return True
        if len(visited)+hashamount == len(grid)*len(grid[0]):
            if not sub_check_filled_grid(grid):
                visited.remove((li,ci))
                return False
            print("DONE")
            print(pcalls)
            return True
        if c != ".":
            if c == "#":
                pass
            res = False
            for i in range(len(dirs)):
                if dirs[i] == 1 and from_connection[i] == False:
                    if i == 0 and (li-1, ci) not in visited:
                        res = p((li,ci), li-1, ci,grid, visited,level+1)
                    if i == 1 and (li, ci+1) not in visited:
                        res = p((li,ci), li, ci+1,grid, visited,level+1)
                    if i == 2 and (li+1, ci) not in visited:
                        res = p((li,ci), li+1, ci,grid, visited,level+1)
                    if i == 3 and (li, ci-1) not in visited:
                        res = p((li,ci), li, ci-1,grid, visited,level+1)
                    if res:
                        return True
            visited.remove((li,ci))
            return res

        pc = sub_conn_find(grid, li, ci)


        for i in range(4):
            if dirs[i] > 0:
                # if coming from here
                if from_connection[i] or pc[i] == False:
                    continue
                cur_conns = from_connection.copy()
                cur_conns[i] = True

                ctemp = sub_char_by_conn(cur_conns)
                if not ctemp:
                    print("ERORORORORO")
                    visited.remove((li,ci))
                    return False
                grid[li][ci] = ctemp


                # try pruning by counting amount of connections in one segment

                indexes_to_check = []
                cp = (li, ci)
                if li + 1 < len(grid):
                    tli, tci = cp[0] + 1, cp[1]
                    indexes_to_check.append((tli, tci))
                if li - 1 >= 0:
                    tli, tci = cp[0] - 1, cp[1]
                    indexes_to_check.append((tli, tci))
                if ci - 1 >= 0:
                    tli, tci = cp[0], cp[1] - 1
                    indexes_to_check.append((tli, tci))
                if ci + 1 < len(grid[0]):
                    tli, tci = cp[0], cp[1] + 1
                    indexes_to_check.append((tli, tci))
                for ind in indexes_to_check:
                    if grid[ind[0]][ind[1]] == ".":
                        if not check_if_possible(grid, ind[0], ind[1]):
                            grid[li][ci] = c
                            visited.remove((li, ci))
                            return False

                # check where i can go
                res = False
#                if li + 1 < len(grid):
                if (li+1, ci) not in visited and cur_conns[2]:
                    res = p((li,ci), li+1,ci, grid, visited,level+1)
#                if li - 1 >= 0:
                if (li-1, ci) not in visited and cur_conns[0]:
                    res = p((li,ci), li-1,ci, grid, visited,level+1)
#                if ci - 1 >= 0:
                if (li, ci-1) not in visited and cur_conns[3]:
                    res = p((li,ci), li,ci-1, grid, visited,level+1)
#                if ci + 1 >= 0:
                if (li, ci+1) not in visited and cur_conns[1]:
                    res = p((li,ci), li,ci+1, grid, visited,level+1)
                if res:
                    return True
        grid[li][ci] = c


        visited.remove((li,ci))
        return False
    visited = set()
    p((107,49),107,48,grid,visited)

    dotc = 0
    for line in grid:
        for c in line:
            print(c, end="")
            if c == ".":
                dotc += 1
        print()
    print(dotc)




    price = calc_price(grid)
    return price








answ = solve(grid)

print(answ)

# puzzle.answer_a = answ    # `a to go to uncomment a
# puzzle.answer_b = answ1
