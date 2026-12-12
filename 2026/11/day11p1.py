instructions = open('input2.txt').read().splitlines()

acc = 2026
for instr in instructions:
    _, instr_part = instr.split(' = ')
    if_parts = instr_part.split(' if ')
    op = if_parts[0]
    
    has_cond = len(if_parts) == 2
    if has_cond:
        _, cmp, num = if_parts[1].split(' ')
        num = int(num)
        if cmp == '>':
            if acc <= num:
                continue
        elif acc >= num:
            continue
        
    left, operand, right = op.split(' ')

    if operand == '-':
        acc = int(left) - acc
    else:
        acc += int(right)       

print(acc)
