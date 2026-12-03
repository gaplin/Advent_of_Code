grid = open('input2.txt').read().splitlines()
n = len(grid)
m = len(grid[0])
trees = set()

for i in range(n):
    for j in range(m):
        if grid[i][j] == '#':
            trees.add((i, j))

trees_list = list(trees)
all_squares = set()
for i, tree_i in enumerate(trees_list):
    i_y, i_x = tree_i
    for j_y, j_x in trees_list[i + 1:]:
        distance_x = j_x - i_x
        distance_y = j_y - i_y
        if distance_x < 0:
            distance_x = -distance_x
            distance_y = -distance_y

        bottom_one = (i_y + distance_x, i_x - distance_y)
        bottom_two = (j_y + distance_x, j_x - distance_y)
        if bottom_one in trees and bottom_two in trees:
            candidate = [tree_i, (j_y, j_x), bottom_one, bottom_two]
            candidate.sort()
            if len(set(candidate)) == 4:
                all_squares.add(tuple(candidate))

print(len(all_squares))