def resolve(knowledge: dict[str, tuple[int, int]], G: dict[str, list], target: str) -> tuple[int, int]:
    if target in knowledge:
        return knowledge[target]

    for op in G[target]:
        if op[0] == 'at':
            knowledge[target] = op[1]
            return op[1]
        if op[0] == 'from':
            l1, l2, from_where = op[1]
            from_location = resolve(knowledge, G, from_where)
            if from_location != None:
                knowledge[target] = (l1 + from_location[0], l2 + from_location[1])
                return (l1 + from_location[0], l2 + from_location[1])
        else:
            b1, b2 = op[1]
            b1_loc, b2_loc = resolve(knowledge, G, b1), resolve(knowledge, G, b2)
            if b1_loc is None or b2_loc is None:
                continue
            knowledge[target] = ((b1_loc[0] + b2_loc[0]) // 2, (b1_loc[1] + b2_loc[1]) // 2)
            return ((b1_loc[0] + b2_loc[0]) // 2, (b1_loc[1] + b2_loc[1]) // 2)

    return None

input = open('input2.txt').read().splitlines()

G = dict[str, list]()

for line in input:
    location = line.split(' ')[0]
    if location not in G:
        G[location] = []
        
    if 'is at' in line:
        part_nums = line.split('is at ')[1]
        num1, num2 = tuple(int(x) for x in part_nums.split(','))
        G[location].append(('at', (num1, num2)))
    elif 'from' in line:
        from_where = line.split(' ')[-1]
        part_nums = line.split(' from ')[0].split('is ')[1]
        num1, num2 = tuple(int(x) for x in part_nums.split(','))
        G[location].append(('from', (num1, num2, from_where)))
    else:
        last_location = line.split(' ')[-1]
        first_location = line.split('between ')[1].split(' and')[0]
        G[location].append(('between', (first_location, last_location)))

knowledge = dict()

dest = resolve(knowledge, G, 'SHOVEL')
print(dest)
