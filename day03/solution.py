from  tqdm import trange, tqdm 

input_file = "day03/input.txt"
# input_file = "day03/test_input.txt"
tree_map = {}
with open(input_file, "r") as f:
    i = 0
    while line := f.readline():
        for j, c in enumerate(line):
            if c == "#":
                tree_map[(i, j)] = 1
        i += 1
max_size = i - 1

def is_square(tree_map, top_left, top_right, bottom_left, bottom_right, skip_top_left=True) -> Bool:
    res = False
    if not skip_top_left:
        res = tree_map.get(top_left, False)
        if not res:
            return False
    
    res = tree_map.get(top_right, False)
    if not res:
        return False

    res = tree_map.get(bottom_left, False)
    if not res:
        return False

    res = tree_map.get(bottom_right, False)
    if not res:
        return False

    return True

def get_square_coord(top_left, size):
    return (
        top_left,
        (top_left[0], top_left[1] + size),
        (top_left[0] + size, top_left[1]),
        (top_left[0] + size, top_left[1] + size)
    )

def get_rotated_square_coord(top_left, size, delta, cw=True):
    if not cw:
        delta = -delta    
    top_right = (top_left[0] + delta, top_left[1] + size)
    bottom_left = (top_left[0] + size, top_left[1] - delta)
    bottom_right = (top_left[0] + size + delta, top_left[1] + size - delta)

    return top_left, top_right, bottom_left, bottom_right
    


square_cnt = 0
for tree in tree_map.keys():
    for size in range(1, max_size + 1):
        coords = get_square_coord(tree, size)
        if is_square(tree_map, *coords, skip_top_left=True):
            square_cnt += 1

print("Part 1, result: ", square_cnt)

square_cnt = 0
for tree in tqdm(tree_map.keys(), position=0):
    for size in range(1, max_size + 1):
        for rot in range(max_size):
            coords = get_rotated_square_coord(tree, size, rot)
            if is_square(tree_map, *coords, skip_top_left=True):
                # print(size, rot, coords)
                square_cnt += 1

print("Part 2, result: ", square_cnt)

