from aocd import get_data, submit
from aocd import puzzle
from itertools import product
example_data = puzzle.examples[0].input_data
data = puzzle.input_data
answ = 0


def parse_data(d):
    return d.split("\n")

# solve here # `s
pd = parse_data(data)

dictionary = "roygbv"
def solve_barcode(barcode: str):
    iterations_done = 0
    for i in range(1, len(barcode)+1):
        for c in product(dictionary,repeat=i):
            iterations_done +=1
            perm_correct = True
            curstr = c
            while len(curstr) < len(barcode):
                curstr += c

            for c_i in range(len(barcode)):
                if barcode[c_i] == '?':
                    continue
                if barcode[c_i] != curstr[c_i]:
                    perm_correct = False
                    break
            if not perm_correct:
                continue
            return len(c)
    exit(-1)

for b in pd:
    answ += solve_barcode(b)
    print(answ)

print(answ)

puzzle.answer_a = answ    # `a to go to uncomment a
# puzzle.answer_b = answ
