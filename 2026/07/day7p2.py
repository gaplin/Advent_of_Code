import numpy as np

lines = open('input2.txt').read().splitlines()

locations = set()
parsed_equations = []

for line in lines:
    if not line.strip():
        continue
    parts = line.split(' ')
    loc = parts[0]
    locations.add(loc)
    
    if 'is at' in line:
        x, y = map(int, line.split('is at ')[1].split(','))
        parsed_equations.append(('at', loc, (x, y)))
    elif 'from' in line:
        from_where = parts[-1]
        dx, dy = map(int, line.split(' from ')[0].split('is ')[1].split(','))
        locations.add(from_where)
        parsed_equations.append(('from', loc, from_where, (dx, dy)))
    elif 'between' in line:
        b1 = line.split('between ')[1].split(' and')[0]
        b2 = parts[-1]
        locations.update([b1, b2])
        parsed_equations.append(('between', loc, b1, b2))

loc_to_idx = {name: i for i, name in enumerate(sorted(locations))}
num_vars = len(loc_to_idx)
num_eqs = len(parsed_equations)

M = np.zeros((num_eqs, num_vars))
B = np.zeros((num_eqs, 2))

for row, eq in enumerate(parsed_equations):
    kind = eq[0]
    if kind == 'at':
        _, loc, coords = eq
        M[row, loc_to_idx[loc]] = 1.0
        B[row] = coords
        
    elif kind == 'from':
        _, loc, from_where, delta = eq
        M[row, loc_to_idx[loc]] = 1.0
        M[row, loc_to_idx[from_where]] = -1.0
        B[row] = delta
        
    elif kind == 'between':
        _, loc, b1, b2 = eq
        M[row, loc_to_idx[loc]] = 1.0
        M[row, loc_to_idx[b1]] = -0.5
        M[row, loc_to_idx[b2]] = -0.5

solution, _, _, _ = np.linalg.lstsq(M, B, rcond=None)

x_idx = loc_to_idx['X']
print("X =", tuple(np.round(solution[x_idx]).astype(int)))
