from aocd import get_data, submit
from aocd import puzzle
example_data = puzzle.examples[0].input_data
data = puzzle.input_data
answ = 0


def parse_data(d):
    l = d.splitlines()
    print(l)
    return (l[0].split(" ")[1], int(l[1].split(" ")[2]), int(l[2].split(" ")[2]))

# solve here # `s
pd = parse_data(data)

def solve_for(passwd, n):
    return passwd+"".join(reversed(passwd[n-1:n+n-1]))

def solve(pd):
    pswd = pd[0]
    n=1
    while len(pswd) < pd[1]+pd[2]:
        pswd = solve_for(pswd,n)
        print(pswd)
        n+=1
    return pswd[pd[1]-1:pd[1]+pd[2]-1]
answ = solve(pd)


print(answ)

puzzle.answer_a = answ    # `a to go to uncomment a
# puzzle.answer_b = answ
