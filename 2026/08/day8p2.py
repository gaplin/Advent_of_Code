import math

def get_char(seed: str, idx: int) -> str:
    seed_len = len(seed)
    while idx >= seed_len:
        offset = idx - seed_len
        k = (math.isqrt(1 + 8 * offset) + 1) // 2
        step_start = seed_len + (k - 1) * k // 2
        pos_in_step = idx - step_start
        idx = (2 * k - 2) - pos_in_step
    return seed[idx]

def get_pass(seed: str, start: int, length: int) -> str:
    return "".join(get_char(seed, i) for i in range(start - 1, start - 1 + length))

lines = open('input2.txt').read().splitlines()
seed = lines[0].split(': ')[1]
start = int(lines[1].split(': ')[1]) + 100000000000000
length = int(lines[2].split(': ')[1])

print(get_pass(seed, start, length))