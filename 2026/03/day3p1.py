grid = open('input2.txt').read().splitlines()
n = len(grid)
m = len(grid[0])
trees = set()

for i in range(n):
    for j in range(m):
        if grid[i][j] == '#':
            trees.add((i, j))

result = 0
trees_list = list(trees)
for i, tree_i in enumerate(trees_list):
    i_y, i_x = tree_i
    for j_y, j_x in trees_list[i + 1:]:
        if j_y != i_y:
            continue
        distance = j_x - i_x
        if distance < 0:
            distance = -distance

        bottom_one = (j_y + distance, i_x)
        bottom_two = (j_y + distance, j_x)
        if bottom_one in trees and bottom_two in trees:
            result += 1

print(result)