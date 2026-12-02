program = open('input2.txt').read().strip()

numeric_pos = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

current_pos = 0
total = 6

result = 0
for c in program:
    target_pos = numeric_pos[c]
    if target_pos > current_pos:
        result += target_pos - current_pos
    else:
        result += total - current_pos + target_pos

    current_pos = target_pos

print(result)