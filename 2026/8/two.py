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
pd = (pd[0], pd[1]+100000000000000, pd[2])

def solve(pd):
    pswd = pd[0]
    n=1
    cli = len(pswd)
    # calc required iteration amount
    x = len(pswd)
    while x < pd[1]+pd[2]:
        x+=n
        n+=1
    req = n - 1
    n = 1
    while cli < pd[1]+pd[2]:
        if len(pswd) < req * 3:
            pswd = pswd + "".join(reversed(pswd[n - 1:n + n - 1]))

        if cli + n + 1 > pd[1]+pd[2]:
            # next iteration the string will contain the password
            r = "".join(reversed(pswd[n:n + n]))
            return r[pd[1]-cli:pd[1]-cli+pd[2]]

        cli += n
        n+=1

answ = solve(pd)


print(answ)

# puzzle.answer_a = answ    # `a to go to uncomment a
puzzle.answer_b = answ
