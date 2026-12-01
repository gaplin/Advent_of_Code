ids = [int(x) for x in open('input2.txt').read().splitlines()]

d = dict()

for id in ids:
    if id not in d:
        d[id] = 0
    d[id] += 1

result = 1
for id, _ in list(sorted(d.items(), reverse=True, key=lambda x : x[1]))[:3]:
    result *= id

print(result)