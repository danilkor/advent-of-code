from aocd import get_data, submit
from aocd import puzzle
example_data = puzzle.examples[0].input_data
data = puzzle.input_data
answ = 0
def parse_data(d):
    print(d)
    return list(d)
# solve here # `s
pd = parse_data(data)
curr_c = 'r'
pattern = list("roygbvroygbv")
alphabet = "rvbgyo"
pd = sorted(pd, key=lambda word: [alphabet.index(c) for c in word])
print(pd)
for d in pd:
    c = 0
    stepping = False
    for i in range(len(pattern)):
        if pattern[i] == curr_c and not stepping:
            stepping = True
            continue
        if stepping:
            c+=1
        if pattern[i] == d and stepping:
            answ+=c
            curr_c = pattern[i]
            break



print(answ)
# puzzle.answer_a = answ    # `a to go to uncomment a
puzzle.answer_b = answ