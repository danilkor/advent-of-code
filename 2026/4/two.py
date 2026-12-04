from aocd import get_data, submit
from aocd import puzzle
from itertools import product
import re
example_data = puzzle.examples[0].input_data
data = puzzle.input_data
answ = 0



def parse_data(d):
    d = d.replace("\n", "")
    return d.split("\n")

# solve here # `s
pd = parse_data(data)

dictionary = "roygbv"
def solve_barcode(barcode: str):
    iterations_done = 0
    for i in range(1, len(barcode)):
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

def compact_barcode(barcode):
    for i in range(16, len(barcode)+1):

        perm_correct= True


        parts = []
        cur_p = ""

        strt = 0
        for ind in range(len(barcode)//i):
            parts.append(barcode[strt:strt+i])
            strt += i
        if len(parts) * i < len(barcode):
            parts.append(barcode[strt:])




        print("parts")
        for c_i in range(i):
            if len(parts[0]) <= c_i:
                print()

            comp_c = ''

            for p in parts:
                if c_i < len(p):
                    if p[c_i] != '?':
                        comp_c = p[c_i]

            if comp_c == '':
                continue
            for b in parts:
                if c_i >= len(b):
                    continue
                if b[c_i] == '?':
                    continue
                if b[c_i] != comp_c:
                    perm_correct = False
                    break
            if not perm_correct:
                break
        if not perm_correct:
            continue
        else:
            return i
    print("Nothing found")
    return -1


for b in pd:
    answ += compact_barcode(b)
    print(answ)

print(answ)

# puzzle.answer_a = answ    # `a to go to uncomment a
puzzle.answer_b = answ
