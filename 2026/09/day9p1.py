def connected_broken(grid: int, n: int, m: int, i1: int, j1:int, i2: int, j2: int) -> bool:
    assert 0 <= i1 < n and 0 <= j1 < m and grid[i1][j1] == '.'
    if i2 < 0 or i2 >= n or j2 < 0 or j2 >= m:
        return False

    symbol = grid[i2][j2]
    di, dj = i2 - i1, j2 - j1
    if di == -1:
        return symbol in '.|F7'
    if di == 1:
        return symbol in '.|LJ'
    if dj == -1:
        return symbol in '.-LF'
    if dj == 1:
        return symbol in '.-J7'

    raise Exception('wrong direction') 

def get_symbol(dir1: tuple[int, int], dir2: tuple[int, int]) -> str:
    if dir1[0] != 0 and dir2[0] != 0:
        return '|'
    if dir1[1] != 0 and dir2[1] != 0:
        return '-'

    if (dir1[0] == -1 and dir2[1] == 1) or (dir2[0] == -1 and dir1[1] == 1):
        return 'L'
    
    if (dir1[0] == -1 and dir2[1] == -1) or (dir2[0] == -1 and dir1[1] == -1):
        return 'J'

    if (dir1[0] == 1 and dir2[1] == 1) or (dir2[0] == 1 and dir1[1] == 1):
        return 'F'

    if (dir1[0] == 1 and dir2[1] == -1) or (dir2[0] == 1 and dir1[1] == -1):
        return '7'

    print(dir1, dir2)
    raise Exception('Unknown combination') 

def iterate(grid: int, n: int, m: int) -> int:
    changed = 0
    dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    for i in range(n):
        for j in range(m):
            if grid[i][j] != '.':
                continue
            connected_with_known = []
            connected_with_unknown = []
            for di, dj in dirs:
                if connected_broken(grid, n, m, i, j, i + di, j + dj):
                    if grid[i + di][j + dj] == '.':
                        connected_with_unknown.append((di, dj))
                    else:
                        connected_with_known.append((di, dj))

            if len(connected_with_known) == 2:
                grid[i][j] = get_symbol(connected_with_known[0], connected_with_known[1])
                changed += 1
            elif len(connected_with_known) + len(connected_with_unknown) == 2:
                syms = [*connected_with_known, *connected_with_unknown]
                grid[i][j] = get_symbol(syms[0], syms[1])
                changed += 1


    return changed

def score(symbol):
    scores = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }
    if symbol in scores:
        return scores[symbol]

    return 0

def get_result(grid, n, m) -> int:
    result = 0
    for i in range(n):
        for j in range(m):
            sc = score(grid[i][j])
            if sc != 0:
                result += sc * (1 + i + j * 1000) 
    return result


input = open('input2.txt').read().splitlines()
grid = [[x for x in row] for row in input]
n = len(grid)
m = len(grid[0])

while True:
    changed = iterate(grid, n, m)
    if changed == 0:
        break

print(get_result(grid, n, m))