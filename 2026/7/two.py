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


def solve_p1(pd):
    known_pos = set()
    positions = dict()
    to_process = set(["SHOVEL"])
    SHOVEL_FOUND = False
    while not SHOVEL_FOUND:
        for line in pd:
            p = line.split(" ")[0]
            if p in known_pos:
                if p == "SHOVEL":
                    return positions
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


# solve here # `s
pd = parse_data(data)

positions = solve_p1(pd)

def solve(pd, positions):
    targetx, targety = 0,0
    solver = z3.Solver()
    variables = dict()
    for pos,v in positions.items():
        px = Real(pos+"x")
        py = Real(pos+"y")
        solver.append(px == v[0])
        solver.append(py == v[1])
        variables[pos+"x"] = px
        variables[pos+"y"] = py

    def get_var(name):
        if not name in variables.keys():
            variables[name] = Real(name)

        return variables[name]
    for line in pd:
        s = line.split(" ")
        p = s[0]
        x = get_var(p + "x")
        y = get_var(p + "y")
        if p == "X":
            targety = y
            targetx = x
        if "is at" in line:
            c = s[3].split(",")
            solver.append(x == int(c[0]))
            solver.append(y == int(c[1]))
        if "between" in line:
            p1 = s[3]
            p2 = s[5]
            x1 = get_var(p1+"x")
            y1 = get_var(p1+"y")
            x2 = get_var(p2+"x")
            y2 = get_var(p2+"y")
            solver.append(x == z3.Sum(x1+x2)/2,y == z3.Sum(y1+y2)/2)

        if "from" in line:
            c = [int(a) for a in s[2].split(",")]
            x2 = get_var(s[-1]+"x")
            y2 = get_var(s[-1]+"y")
            solver.append(x == z3.Sum(c[0]+x2))
            solver.append(y == z3.Sum(c[1]+y2))
    #print(solver)
    #print(list(solver.solve_for([targetx, targety])))
    print(list(solver.assertions()))
    both = list(solver.solutions([targetx,targety]))
    print(both)
    solves_for_x = list(solver.solutions(targetx))
    print(solves_for_x)
    solves_for_y = list(solver.solutions(targety))
    print(solves_for_y)
    solver.push()
    for m in solves_for_x:
        solver.add(targetx == m)
        print(m)
        if solver.check() == z3.sat:
            solves_for_y = list(solver.solutions(targety))
            print(solves_for_y)
            #return f"{m},{solver.model()[targety]}"
        solver.pop()

    #print(f"{list(solver.solutions(targetx, targety))}\n{list(solver.solutions(targety))}")
    return f"{solver.model()[targetx]},{solver.model()[targety]}"



answ = solve(pd,positions)
print(answ)

# puzzle.answer_a = sol    # `a to go to uncomment a
puzzle.answer_b = answ
