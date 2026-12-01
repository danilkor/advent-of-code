from aocd import get_data, submit
from aocd import puzzle
example_data = puzzle.examples[0].input_data.split("\n")
data = puzzle.input_data.split("\n")

data = example_data

answ = 0
def parse_data(d):
    return [int(line) for line in d]
# solve here # `s
pd = parse_data(data)

print(answ)
# puzzle.answer_a = answ    # `a to go to uncomment a
# puzzle.answer_b = answ