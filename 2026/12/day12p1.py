from collections import deque
import heapq

input = open('input.txt').read().splitlines()

rooms = dict[str, list[list[str]]]()
current_grid = []
current_room = None
for line in input:
    if line == '':
        if current_room != None:
            if current_grid:
                rooms[current_room].append(current_grid)
                current_grid = []
            if len(rooms[current_room]) == 2:
                current_room = None
        continue
    if current_room == None:
        room = line.split('"')[1]
        current_room = room
        rooms[current_room] = []
    else:
        current_grid.append(line)

rooms[current_room].append(current_grid)


def get_doors(n):
    doors = {}
    for i in range(n):
        doors[('T', i)] = (0, i)
        doors[('B', i)] = (n - 1, i)
        doors[('L', i)] = (i, 0)
        doors[('R', i)] = (i, n - 1)
    return doors

def get_base_distances(plain_grid):
    n = len(plain_grid)
    doors = get_doors(n)
    open_doors = {d: pos for d, pos in doors.items() if plain_grid[pos[0]][pos[1]] != '#'}
    
    dists = {}
    for d1, start in open_doors.items():
        q = deque([(start[0], start[1], 0)])
        visited = {start: 0}
        while q:
            r, c, d = q.popleft()
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and plain_grid[nr][nc] != '#':
                    if (nr, nc) not in visited:
                        visited[(nr, nc)] = d + 1
                        q.append((nr, nc, d + 1))
        for d2, end in open_doors.items():
            if end in visited:
                dists[(d1, d2)] = visited[end]
    return dists

N = len(next(iter(rooms.values()))[0])
DOORS = get_doors(N)

dp = {0: {}}
for r_name, grids in rooms.items():
    dp[0][r_name] = get_base_distances(grids[1])

RECURSIONS = 8
for depth in range(1, RECURSIONS + 2):
    dp[depth] = {}
    for r_name, grids in rooms.items():
        template = grids[0]
        adj = {}
        
        def add_edge(u, v, w):
            adj.setdefault(u, []).append((v, w))
            adj.setdefault(v, []).append((u, w))

        for r in range(N):
            for c in range(N):
                sub_type = template[r][c]
                for (d1, d2), cost in dp[depth - 1][sub_type].items():
                    if d1 < d2:
                        add_edge((r, c, d1), (r, c, d2), cost)

        for r in range(N):
            for c in range(N):
                for i in range(N):
                    if c + 1 < N:
                        add_edge((r, c, ('R', i)), (r, c + 1, ('L', i)), 1)
                    if r + 1 < N:
                        add_edge((r, c, ('B', i)), (r + 1, c, ('T', i)), 1)

        outer_doors = {}
        for (side, idx), (r, c) in DOORS.items():
            outer_doors[(side, idx)] = (r, c, (side, idx))

        room_dists = {}
        for d1, start_node in outer_doors.items():
            if start_node not in adj:
                continue
            pq = [(0, start_node)]
            min_dist = {start_node: 0}
            while pq:
                d, u = heapq.heappop(pq)
                if d > min_dist.get(u, float('inf')):
                    continue
                for v, w in adj.get(u, []):
                    if d + w < min_dist.get(v, float('inf')):
                        min_dist[v] = d + w
                        heapq.heappush(pq, (d + w, v))
            for d2, end_node in outer_doors.items():
                if end_node in min_dist:
                    room_dists[(d1, d2)] = min_dist[end_node]
                    
        dp[depth][r_name] = room_dists

target = dp[RECURSIONS + 1]['T']
ans = min(
    cost for ((s1, _), (s2, _)), cost in target.items()
    if s1 == 'L' and s2 == 'R'
)
print(ans)