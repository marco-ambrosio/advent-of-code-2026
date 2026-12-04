input_file = "day04/input.txt"
# input_file = "day04/test_input.txt"

chars = 'roygbv'
chars = set(chars)

with open(input_file) as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]
# print(lines)

def get_period_len(line: str):
    line_set = set(line)
    if len(line_set) == 1 or (len(line_set) == 2 and '?' in line_set):
        return 1

    # other non trivial cases period >= 2
    period = 2
    flag = False
    while not flag:
        for i in range(period):
            # check that all the elements at period distance from i are equals or '?' otherwise increment period
            pos_set = set(line[i::period])
            # print(f'{i=} {period=} {line[i::period]=}')
            if len(pos_set) == 1 or (len(pos_set) == 2 and '?' in pos_set):
                if i == period - 1:
                    # if we pass the control for all the elements in the period distance than we have our minimim set
                    flag = True
                continue
            period += 1
            break

        if period >= len(line):
            flag = True
    return period

instructions_len: list[int] = []
for line in lines:
    p = get_period_len(line)
    instructions_len.append(p)    
print("Part 1, result: ", sum(instructions_len))

line = ''.join(lines)
p = get_period_len(line)
print("Part 2, result: ", p)


        