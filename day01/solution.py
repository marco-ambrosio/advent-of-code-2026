from collections import Counter

input_file = "day01/input.txt"
with open(input_file, "r") as f:
    lines = f.read().splitlines()
    lines = [int(line) for line in lines]

c = Counter(lines)

res = 1
for v, _ in c.most_common(3):
    res *= v

print("Part 1, result: ", res)

res = 1 
for v, _ in c.most_common()[-3:]:
    res *= v

print("Part 2, result: ", res)
