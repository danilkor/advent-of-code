from aocd import get_data, submit
from aocd import puzzle
from pwnlib.constants.darwin.aarch64 import kEnTrFlagNoWork
from z3 import Int, Real
import z3

example_data = puzzle.examples[0].input_data
data = puzzle.input_data
#data = example_data
def parse_data(d):
    return d.split("\n")


# solve here # `s
pd = parse_data(data)


def solve(pd):
    known_pos = set()
    positions = dict()
    to_process = set(["SHOVEL"])
    SHOVEL_FOUND = False
    while not SHOVEL_FOUND:
        for line in pd:
            p = line.split(" ")[0]
            if p in known_pos:
                if p == "SHOVEL":
                    return ((positions[p][0], positions[p][1]))
                continue
            if p in to_process:
                if "is at" in line:
                    c = line.split(" ")[3]
                    positions[p] = (int(c.split(",")[0]), int(c.split(",")[1]))
                    known_pos.add(p)
                    to_process.remove(p)
                if "from" in line:
                    fc = line.split(" ")[-1]
                    if fc not in known_pos:
                        to_process.add(fc)
                        continue
                    calc = (int(line.split(" ")[2].split(",")[0]), int(line.split(" ")[2].split(",")[1]))

                    cord = (positions[fc][0] + calc[0], positions[fc][1] + calc[1])
                    known_pos.add(p)
                    to_process.remove(p)
                    positions[p] = cord

                if "between" in line:
                    s = line.split(" ")
                    if s[3] not in known_pos:
                        to_process.add(s[3])
                        continue
                    if s[5] not in known_pos:
                        to_process.add(s[5])
                        continue
                    c1 = positions[s[3]]
                    c2 = positions[s[5]]

                    cords = (min(c1[0], c2[0]) + int(abs(c1[0] - c2[0]) / 2),
                             min(c1[1], c2[1]) + int(abs(c1[1] - c2[1]) / 2))
                    known_pos.add(p)
                    to_process.remove(p)
                    positions[p] = cords


answ = solve(pd)
sol = f"{int(answ[0])},{int(answ[1])}"
print(sol)

puzzle.answer_a = sol    # `a to go to uncomment a
# puzzle.answer_b = answ
