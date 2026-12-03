from aocd import get_data, submit
from aocd import puzzle
from python_lalib import mt_brute
import time
example_data = puzzle.examples[0].input_data
data = puzzle.input_data

answ = 0


def parse_data(d):
    grid = [list(line) for line in d.split("\n")]
    return grid

# solve here # `s
pd = parse_data(data)
print(pd)
t0 = time.perf_counter()
def solve_for_i(pd, si, ei):
    answ = 0
    for line_i in range(si, ei):
        line = pd[line_i]
        for c_i in range(len(pd[line_i])):
            i = 0
            while line_i+i<len(pd)-1 and c_i+i <len(line)-1:
                i+=1
                rot = 0
                while rot < i:
                    if line[c_i + rot] == "#" and pd[line_i+rot][c_i+i]=="#" and pd[line_i+i-rot][c_i]=="#"and pd[line_i+i][c_i+i-rot]=="#":
                        answ+=1
                    rot +=1
    return answ



result = mt_brute.bruteforce(pd, solve_for_i, 0, len(pd), thread_count=24)
answ = result



print(answ)
ellapsed = time.perf_counter()-t0
print(ellapsed)

# puzzle.answer_a = answ    # `a to go to uncomment a
#puzzle.answer_b = answ
