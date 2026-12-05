import sys
sys.setrecursionlimit(1000000)

def count_digits(val: int) -> int:
    res = 1
    while val >= 10:
        val //= 10
        res += 1
    return res

def append(acc: int, value: int, num_of_digits: int) -> int:
    return acc * (10 ** num_of_digits) + value

def multiply(acc: int, value: int) -> int:
    return acc * value

def divide(acc: int, value: int) -> int:
    return acc // value

def replace(acc: int, fr: int, to: int) -> int:
    result = 0
    p = 1
    while acc >= 10:
        digit = acc % 10
        acc //= 10
        if digit == fr:
            digit = to

        result += digit * p
        p *= 10

    if acc == fr:
        acc = to
    result += acc * p

    return result

def oct(acc: int) -> int:
    result = 0
    p = 1
    while acc > 0:
        result += (acc % 8) * p
        acc //= 8
        p *= 10

    return result

def bksp(acc: int) -> int:
    return acc // 10

def to_func(text_op: str):
    val = text_op[1:-1]
    if val == 'bksp':
        return bksp
    if val == 'oct':
        return oct
    if '->' in val:
        nums = [int(x) for x in val.split('->')]
        return lambda x: replace(x, nums[0], nums[1])
    if '/' in val:
        num = int(val[1:])
        return lambda x: divide(x, num)
    if '*' in val:
        num = int(val[1:])
        return lambda x: multiply(x, num)
    num = int(val)
    return lambda x: append(x, num, count_digits(num))

def sum_possibilities(funcs: list) -> int:
    all_nums = set()
    def fill_possibilities(current: int) -> None:
        all_nums.add(current)

        for func in funcs:
            next_num = func(current)
            if next_num not in all_nums and count_digits(next_num) <= 4:
                fill_possibilities(func(current))

    fill_possibilities(0)

    result = 0
    for num in all_nums:
        result += num
    return result


ops = open('input2.txt').read().strip().split(' ')
funcs = [to_func(x) for x in ops]

print(sum_possibilities(funcs))