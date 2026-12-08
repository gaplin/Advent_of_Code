def get_pass(seed: str, start: int, length: int) -> str:
    current = seed
    step = 1
    while len(current) < start + length:
        part = current[step - 1:step - 1 + step]
        current += part[::-1]
        step += 1

    return current[start - 1:start + length - 1]


input = open('input2.txt').read().splitlines()

seed = input[0].split(': ')[1]
start = int(input[1].split(': ')[1])
length = int(input[2].split(': ')[1])

print(get_pass(seed, start, length))

