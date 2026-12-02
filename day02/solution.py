from copy import deepcopy
from collections import Counter

input_file = "day02/input.txt"
# input_file = "day02/test_input.txt"
with open(input_file, "r") as f:
    commands = f.read()

wps = {letter: i for i, letter in enumerate('roygbv')}

path_length = 0
prev_wp = 0
for c in commands:
    wp = wps[c]
    wrap = len(wps) if wp <= prev_wp else 0
    path_length += wrap + wp - prev_wp
    prev_wp = wp

print("Part 1, result: ", path_length)

weights = deepcopy(wps)
weights[list(weights.keys())[0]] = len(wps)
commands_list = [l for l in commands]
commands_list = sorted(commands_list, key=lambda x: weights[x], reverse=True)
path_length = 0
prev_wp = 0
for c in commands_list:
    wp = wps[c]
    wrap = len(wps) if wp <= prev_wp else 0
    path_length += wrap + wp - prev_wp
    prev_wp = wp
print("Part 2, result: ", path_length)



