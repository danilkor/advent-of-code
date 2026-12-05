from aocd import get_data, submit
from aocd import puzzle
from itertools import product
from functools import lru_cache
example_data = puzzle.examples[0].input_data
data = puzzle.input_data
answ = 0

print(data)

def parse_data(d):
    buttons = d.replace("[","").replace("]","").split(" ")
    return buttons

# solve here # `s
pd = parse_data(data)
buttons = []
for b in pd:
    if "*" in b:
        buttons.append((int(b.replace("*", "")), "*"))
    elif "/" in b:
        buttons.append((int(b.replace("/", "")), "/"))
    elif "o" in b:
        buttons.append((-1, "o"))
    elif "b" in b:
        buttons.append((-1, "b"))
    elif "-" in b:
        buttons.append((b.split("->")[0], ">", b.split("->")[1]))
    else:
        buttons.append((int(b), "v"))
def serialize(b):

    if b[1] == "v":
        return f"[{b[0]}]"
    elif b[1] == ">":
        return f"[{b[0]}->{b[2]}"
    elif b[1] == "*":
        return f"[*{b[0]}]"
    elif b[1] == "/":
        return f"[/{b[0]}]"
    elif b[1] == "o":
        return "[oct]"
    elif b[1] == "b":
        return "[bksp]"

def solve_for_it(it):
    bkp = ""
    cur_comb = "0"
    for b in it:
        if len(cur_comb) == 0:
            cur_comb = '0'
        bkp = cur_comb
        if b[1] == "v":
            if cur_comb == "0":
                cur_comb = str(b[0])
                continue
            cur_comb += str(b[0])
        elif b[1] == ">":
            cur_comb = cur_comb.replace(b[0], b[2])
        elif b[1] == "*":
            cur_comb = str(int(cur_comb) * b[0])
        elif b[1] == "/":
            cur_comb = str(int(cur_comb) // b[0])
        elif b[1] == "o":
            cur_comb = str(oct(int(cur_comb)))[2:]
        elif b[1] == "b":
            cur_comb = cur_comb[:-1]
        if len(cur_comb) > 4:
            cur_comb = bkp
    if len(cur_comb) == 0:
        cur_comb = '0'
    return cur_comb


def solve(buttons):
    all_solves = []
    seen = set()
    sum = 0
    for it in product(buttons):
        solved = int(solve_for_it(it))
        if solved not in seen:
            seen.add(solved)
            sum += solved

    return sum
answ = solve(buttons)



print(answ)

#puzzle.answer_a = answ    # `a to go to uncomment a
puzzle.answer_b = answ
