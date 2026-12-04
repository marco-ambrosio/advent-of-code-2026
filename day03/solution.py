from tqdm import tqdm

input_file = "day03/input.txt"
# input_file = "day03/test_input.txt" #  sol1: 91, sol2: 196
full_matrix: list[list[str]] = []
trees: list[tuple[int, int]]= []
with open(input_file, "r") as f:
    i = 0
    while line := f.readline().strip():
        full_matrix.append([])
        for j, c in enumerate(line):
            full_matrix[i].append(c)
            if c == "#":
                trees.append((i, j))
        i += 1
SIZE = len(full_matrix)
tree_set = set(trees)

square_1_cnt = 0
square_cnt = 0

for i_top_l, top_l in (enumerate(tqdm(trees))):
    for top_r in trees[i_top_l + 1:]:
        d_row = top_r[0] - top_l[0]
        d_col = top_r[1] - top_l[1]

        if d_col <= 0: # d_row is built to be > 0 
            continue
        
        bot_l = (top_l[0] + d_col, top_l[1] - d_row)
        bot_r = (top_r[0] + d_col, top_r[1] - d_row)
        if bot_l not in tree_set or bot_r not in tree_set:
            continue

        # print(top_l, top_r, bot_l, bot_r)
        # print(d_row, d_col)

        square_cnt += 1

        if d_row == 0:
            square_1_cnt += 1 

print("Part 1, result: ", square_1_cnt)
print("Part 2, result: ", square_cnt)

