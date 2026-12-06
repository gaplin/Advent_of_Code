def get_sqrt(val: int) -> int:
    for i in range(val):
        if i * i == val:
            return i
    raise Exception('not square')

def fill_edges(G: dict[int, list[int]], visited: set[int], grid: list[list[int]], si: int, sj: int) -> None:
    assert si == sj and si > 0


def create_grid(G: dict[int, list[int]], a: int) -> list[list[int]]:
    result = [[-1 for _ in range(a)] for _ in range(a)]

    corner = None
    for u, vs in G.items():
        if len(vs) == 2:
            corner = u
            break

    assert corner != None 

    visited = set[int]()
    visited.add(corner)
    current = corner
    visited.add(corner)
    result[0][0] = corner
    di, dj = 0, 1
    pi, pj = 0, 1
    while (pi, pj) != (0, 0):
        for v in G[current]:
            if v in visited or len(G[v]) == 4:
                continue
            result[pi][pj] = v
            visited.add(v)
            current = v
            if len(G[v]) == 2:
                di, dj = dj, -di
            pi, pj = pi + di, pj + dj
            break

    for i in range(1, a - 1):
        for j in range(1, a - 1):
            left = result[i][j - 1]
            top = result[i - 1][j]
            candidates = set(G[left]) & set(G[top])
            resulting = None
            for v in candidates:
                if v in visited:
                    continue

                assert resulting == None
                resulting = v

            assert resulting != None
            visited.add(resulting)
            result[i][j] = resulting
    
    return result

def get_vector_if_valid(grid: list[list[int]], references: list[tuple[int, int]], a: int):
    grid_pos = [None, None, None]
    for i in range(a):
        for j in range(a):
            if grid[i][j] in [1, 2, 3]:
                grid_pos[grid[i][j] - 1] = (i, j)

    assert grid_pos[0] != None and grid_pos[1] != None and grid_pos[2] != None

    vector1 = (references[0][0] - grid_pos[0][0], references[0][1] - grid_pos[0][1])
    vector2 = (references[1][0] - grid_pos[1][0], references[1][1] - grid_pos[1][1])
    vector3 = (references[2][0] - grid_pos[2][0], references[2][1] - grid_pos[2][1])

    if vector1 == vector2 == vector3:
        return vector1
    return None

def flip(grid: list[list[int]], a: int) -> list[list[int]]:
    result = [[0 for _ in range(a)] for _ in range(a)]
    for i in range(a):
        for j in range(a):
            result[i][a - 1 - j] = grid[i][j]

    return result

def rotate(grid: list[list[int]], a: int) -> list[list[int]]:
    result = [[0 for _ in range(a)] for _ in range(a)]
    for i in range(a):
        for j in range(a):
            result[j][a - 1 - i] = grid[i][j]

    return result

def get_val_cords(grid: list[list[int]], val: int, a: int, vector: tuple[int, int]) -> tuple[int, int]:
    result = None
    for i in range(a):
        for j in range(a):
            if grid[i][j] == val:
                result = (i, j)
                break
        else:
            continue
        break

    assert result != None
    return (result[0] + vector[0], result[1] + vector[1])

def get_val_cords_with_rotations(grid: list[list[int]], val: int, a: int, references: list[tuple[int, int]]) -> tuple[int, int]:
    vec = get_vector_if_valid(grid, references, a)
    if vec:
        return get_val_cords(grid, val, a, vec)

    flipped = flip(grid, a)
    vec = get_vector_if_valid(flipped, references, a)
    if vec:
        return get_val_cords(flipped, val, a, vec)

    for _ in range(3):
        grid = rotate(grid, a)
        vec = get_vector_if_valid(grid, references, a)
        if vec:
            return get_val_cords(grid, val, a, vec)
        flipped = rotate(flipped, a)
        vec = get_vector_if_valid(flipped, references, a)
        if vec:
            return get_val_cords(flipped, val, a, vec)

    raise Exception('Val not reachable')

input = open('input2.txt').read().splitlines()

G = dict[int, list[int]]()

for line in input:
    u, vs = tuple(line.split('-'))
    u = int(u)
    if u not in G:
        G[u] = []
    for v in vs.split(','):
        v = int(v)
        if v not in G:
            G[v] = []
        if v not in G[u]:
            G[u].append(v)
        if u not in G[v]:
            G[v].append(u)

nodes_count = len(G.keys())
a = get_sqrt(nodes_count)

grid = create_grid(G, a)

# references = [(11, 20), (10, 22), (12, 20)]
# to_find = 7
references = [(47, 30), (29, 59), (56, 35)]
to_find = 2026

print(get_val_cords_with_rotations(grid, to_find, a, references))