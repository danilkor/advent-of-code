

from aocd import get_data, submit
from aocd import puzzle
from pwnlib.constants.darwin.aarch64 import kEnTrFlagNoWork

example_data = puzzle.examples[0].input_data
data = puzzle.input_data
answ = 0
data = example_data


def parse_data(d):
    return d.split("\n")

# solve here # `s
pd = parse_data(data)
def solve(pd):
    known_pos = set()
    positions = dict()
    SHOVEL_FOUND=False
    while not SHOVEL_FOUND:
        for line in pd:
            if "is at" in line:
                p = line.split(" ")[0]
                if p in known_pos:
                    continue
                c = line.split(" ")[3]
                positions[p] = (int(c.split(",")[0]),int(c.split(",")[1]))
                known_pos.add(p)
                if p == "SHOVEL":
                    return cords
                pass
            if "from" in line:
                fc = line.split(" ")[-1]
                if fc not in known_pos:
                    continue
                p = line.split(" ")[0]
                if p in known_pos:
                    continue
                calc = (int(line.split(" ")[2].split(",")[0]),int(line.split(" ")[2].split(",")[1]))

                cord = (positions[fc][0]+calc[0],positions[fc][1]+calc[1])
                known_pos.add(p)
                positions[p] = cord
                if p == "SHOVEL":
                    return cords
                pass
            if "between" in line:
                s = line.split(" ")
                p = s[0]
                if p in known_pos:
                    continue
                if s[3] not in known_pos or s[5] not in known_pos:
                    continue
                c1 = positions[s[3]]
                c2 = positions[s[5]]

                cords = (min(c1[0],c2[0])+int(abs(c1[0]-c2[0])/2),min(c1[1],c2[1])+int(abs(c1[1]-c2[1])/2))
                known_pos.add(p)
                positions[p] = cords
                if p == "SHOVEL":
                    SHOVEL_FOUND= True
                    return cords

                pass

answ = solve(pd)
sol = f"{int(answ[0])},{int(answ[1])}"
print(sol)

#puzzle.answer_a = sol    # `a to go to uncomment a
# puzzle.answer_b = answ
