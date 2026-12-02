def get_distance(current_pos: int, target_pos: int, total: int):
    if target_pos > current_pos:
        return target_pos - current_pos
    return total - current_pos + target_pos

def find_max(occurs: dict[str, int], char_pos: list[str], current_pos: int, total: int) -> tuple[int, str]:
    current_max = 0
    current_char = ''
    for idx, c in enumerate(char_pos):
        if c not in occurs:
            continue
        distance = get_distance(current_pos=current_pos, target_pos=idx, total=total)
        if distance > current_max:
            current_max = distance
            current_char = c

    return (current_max, current_char)


program = open('input2.txt').read().strip()

numeric_pos = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

char_pos = ['r', 'o', 'y', 'g', 'b', 'v']

occurs = dict()

for c in program:
    if c not in occurs:
        occurs[c] = 0
    occurs[c] += 1

current_pos = 0
total = 6
result = 0
while len(occurs) > 0:
    traveled, next_char = find_max(occurs, char_pos, current_pos, total)
    result += traveled
    occurs[next_char] -= 1
    if occurs[next_char] == 0:
        occurs.pop(next_char)

    current_pos = numeric_pos[next_char]

print(result)