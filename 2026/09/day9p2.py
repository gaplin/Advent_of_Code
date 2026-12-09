import copy

DIRS = [(0, 1), (0, -1), (1, 0), (-1, 0)]

PIPE_DIRS = {
    '|': {(-1, 0), (1, 0)},
    '-': {(0, -1), (0, 1)},
    'L': {(-1, 0), (0, 1)},
    'J': {(-1, 0), (0, -1)},
    'F': {(1, 0), (0, 1)},
    '7': {(1, 0), (0, -1)},
}

def connected_broken(grid, n, m, i1, j1, i2, j2) -> bool:
    if i2 < 0 or i2 >= n or j2 < 0 or j2 >= m:
        return False
    symbol = grid[i2][j2]
    di, dj = i2 - i1, j2 - j1
    if di == -1: return symbol in '.|F7'
    if di == 1:  return symbol in '.|LJ'
    if dj == -1: return symbol in '.-LF'
    if dj == 1:  return symbol in '.-J7'
    return False

def get_symbol(dir1: tuple[int, int], dir2: tuple[int, int]) -> str:
    pair = {dir1, dir2}
    for sym, dirs in PIPE_DIRS.items():
        if dirs == pair:
            return sym
    raise Exception(f'Unknown combination: {dir1}, {dir2}')

def is_valid_and_single_circuit(grid, n, m) -> bool:
    total_pipe_cells = 0
    visited = set()

    for i in range(n):
        for j in range(m):
            sym = grid[i][j]
            if sym == '#':
                continue
            total_pipe_cells += 1
            if sym == '.':
                continue

            for di, dj in PIPE_DIRS[sym]:
                ni, nj = i + di, j + dj
                if not (0 <= ni < n and 0 <= nj < m) or grid[ni][nj] == '#':
                    return False
                if grid[ni][nj] != '.' and (-di, -dj) not in PIPE_DIRS[grid[ni][nj]]:
                    return False

    for i in range(n):
        for j in range(m):
            if grid[i][j] in PIPE_DIRS and (i, j) not in visited:
                comp = set()
                stack = [(i, j)]
                is_closed = True
                while stack:
                    ci, cj = stack.pop()
                    if (ci, cj) in comp:
                        continue
                    comp.add((ci, cj))
                    for di, dj in PIPE_DIRS[grid[ci][cj]]:
                        ni, nj = ci + di, cj + dj
                        if grid[ni][nj] == '.':
                            is_closed = False  # Still has open ends
                        elif (ni, nj) not in comp:
                            stack.append((ni, nj))
                visited.update(comp)
                # If a loop is completely closed, it MUST include every non-'#' cell
                if is_closed and len(comp) != total_pipe_cells:
                    return False
    return True

def propagate(grid, n, m) -> bool:
    while True:
        changed = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] != '.':
                    continue
                known = []
                unknown = []
                for di, dj in DIRS:
                    if connected_broken(grid, n, m, i, j, i + di, j + dj):
                        if grid[i + di][j + dj] == '.':
                            unknown.append((di, dj))
                        else:
                            known.append((di, dj))

                if len(known) > 2 or len(known) + len(unknown) < 2:
                    return False

                if len(known) == 2:
                    grid[i][j] = get_symbol(known[0], known[1])
                    changed += 1
                elif len(known) + len(unknown) == 2:
                    syms = known + unknown
                    grid[i][j] = get_symbol(syms[0], syms[1])
                    changed += 1

        if not is_valid_and_single_circuit(grid, n, m):
            return False
        if changed == 0:
            break
    return True

def solve(grid, n, m):
    if not propagate(grid, n, m):
        return None

    best_cell = None
    best_options = None

    for i in range(n):
        for j in range(m):
            if grid[i][j] == '.':
                known = []
                unknown = []
                for di, dj in DIRS:
                    if connected_broken(grid, n, m, i, j, i + di, j + dj):
                        if grid[i + di][j + dj] == '.':
                            unknown.append((di, dj))
                        else:
                            known.append((di, dj))
                
                options = []
                if len(known) == 1:
                    for u in unknown:
                        options.append((known[0], u))
                elif len(known) == 0:
                    for idx1 in range(len(unknown)):
                        for idx2 in range(idx1 + 1, len(unknown)):
                            options.append((unknown[idx1], unknown[idx2]))

                if best_options is None or len(options) < len(best_options):
                    best_cell = (i, j)
                    best_options = options

    if best_cell is None:
        return grid

    bi, bj = best_cell
    for d1, d2 in best_options:
        next_grid = copy.deepcopy(grid)
        next_grid[bi][bj] = get_symbol(d1, d2)
        res = solve(next_grid, n, m)
        if res is not None:
            return res

    return None

def score(symbol):
    return {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}.get(symbol, 0)

def get_result(grid, n, m) -> int:
    return sum(
        score(grid[i][j]) * (1 + i + j * 1000)
        for i in range(n) for j in range(m)
    )

raw_input = open('input2.txt').read().splitlines()
grid = [list(row) for row in raw_input]
n, m = len(grid), len(grid[0])

solved_grid = solve(grid, n, m)
if solved_grid:
    for row in solved_grid:
        print("".join(row))
    print("Score:", get_result(solved_grid, n, m))
else:
    print("No valid circuit found.")
