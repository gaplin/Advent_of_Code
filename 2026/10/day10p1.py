from collections import deque

DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def BFS_s(grid: list[str], pi: int, pj: int) -> int:
    visited = set[tuple[int, int]]()
    visited.add((pi, pj))
    q = deque()
    q.append((pi, pj))
    distance = 0
    while q:
        n = len(q)
        while n > 0:
            i, j = q.popleft()
            if grid[i][j] == 'S':
                return distance
            for di, dj in DIRECTIONS:
                ni, nj = i + di, j + dj
                if (ni, nj) in visited:
                    continue
                symbol = grid[ni][nj]
                if symbol != '#':
                    visited.add((ni, nj))
                    q.append((ni, nj))
            n -= 1
        distance += 1

    raise Exception('S not found')

input = open('input2.txt').read().splitlines()

grids = []
current_grid = []
for line in input:
    if line == '':
        grids.append(current_grid)
        current_grid = []
    else:
        current_grid.append(line)

grids.append(current_grid)

result = 1
for grid in grids:
    grid_result = 0
    n, m = len(grid), len(grid[0])
    for i in range(n):
        for j in range(m):
            if grid[i][j] == '@':
                grid_result += BFS_s(grid, i, j)
    
    result *= grid_result

print(result)