from aocd import get_data, submit
from aocd import puzzle
example_data = puzzle.examples[0].input_data.split("\n")
data = puzzle.input_data.split("\n")


answ = 0
# solve here # `s
como = dict()
for line in data:
    if not line in como.keys():
        como[line]=0
    como[line] += 1

sorted = {k: v for k, v in sorted(como.items(), key=lambda item: item[1])}
answ = int(list(sorted.items())[-1][0])*int(list(sorted.items())[-2][0])*int(list(sorted.items())[-3][0])
print(answ)
puzzle.answer_a = answ    # `a to go to uncomment a
# puzzle.answer_b = answ