from collections import deque

def get_sqrt(val: int) -> int:
    for i in range(val):
        if i * i == val:
            return i
    raise Exception('not square')

def candidates_bfs(G: dict[int, list[int]], u: int, target_distance: int) -> set[int]:
    result = set[int]()
    q =  deque[int]()
    visited = set[int]()
    visited.add(u)
    q.append(u)
    distance = 0
    while q:
        n = len(q)
        for _ in range(n):
            current = q.popleft()
            if distance == target_distance:
                result.add(current)
                continue
            for v in G[current]:
                if v not in visited:
                    visited.add(v)
                    q.append(v)

        distance += 1
    return result

def get_middle(G: dict[int, list[int]], a: int) -> int:
    corners = []
    for u, vs in G.items():
        if len(vs) == 2:
            corners.append(u)

    steps_in_one_dir = a // 2
    candidates = set[int](G.keys())
    for corner in corners:
        candidates &= candidates_bfs(G, corner, steps_in_one_dir * 2)

    assert len(candidates) == 1

    return list(candidates)[0]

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

print(get_middle(G, a))
        