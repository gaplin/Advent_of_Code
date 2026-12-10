import heapq
from collections import deque

DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def compute_distances(grid: list[str]) -> list[list[int]]:
    n, m = len(grid), len(grid[0])
    dist = [[float('inf')] * m for _ in range(n)]
    q = deque()
    
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 'S':
                dist[i][j] = 0
                q.append((i, j))
                
    while q:
        r, c = q.popleft()
        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] != '#':
                if dist[nr][nc] > dist[r][c] + 1:
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr, nc))
    return dist

def solve_grid_astar(grid: list[str], start_positions: list[tuple[int, int]]) -> int:
    dist = compute_distances(grid)
    start_state = tuple(start_positions)
    
    h_start = max(dist[r][c] for r, c in start_state)
    
    pq = [(h_start, 0, start_state)]
    visited = {start_state: 0}
    
    while pq:
        f, g, current_positions = heapq.heappop(pq)
        
        if g > visited.get(current_positions, float('inf')):
            continue
            
        if f == g: 
            return g
            
        for dr, dc in DIRECTIONS:
            new_positions = []
            max_h = 0
            for r, c in current_positions:
                nr, nc = r + dr, c + dc
                if grid[nr][nc] != '#':
                    new_positions.append((nr, nc))
                    if dist[nr][nc] > max_h:
                        max_h = dist[nr][nc]
                else:
                    new_positions.append((r, c))
                    if dist[r][c] > max_h:
                        max_h = dist[r][c]
                        
            t_p = tuple(new_positions)
            new_g = g + 1
            if new_g < visited.get(t_p, float('inf')):
                visited[t_p] = new_g
                heapq.heappush(pq, (new_g + max_h, new_g, t_p))
                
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
    positions = []
    for i in range(n):
        for j in range(m):
            if grid[i][j] == '@':
                positions.append((i, j))
                
    grid_result = solve_grid_astar(grid, positions)
    result *= grid_result

print(result)