instructions = open('input2.txt').read().splitlines()

def count_starting_values(instructions, target=2026):
    intervals = [(target, target)]
    
    for instr in reversed(instructions):
        _, instr_part = instr.split(' = ')
        if_parts = instr_part.split(' if ')
        op = if_parts[0]
        
        has_cond = len(if_parts) == 2
        if has_cond:
            _, cmp, num = if_parts[1].split(' ')
            num = int(num)
            
        left, operand, right = op.split(' ')
        next_intervals = []
        
        for low, high in intervals:
            if operand == '-':
                c = int(left)
                p_low, p_high = c - high, c - low
            else:
                c = int(right)
                p_low, p_high = low - c, high - c
                
            if not has_cond:
                next_intervals.append((p_low, p_high))
            else:
                if cmp == '>':
                    cond_low, cond_high = num + 1, float('inf')
                    else_low, else_high = float('-inf'), num
                else:
                    cond_low, cond_high = float('-inf'), num - 1
                    else_low, else_high = num, float('inf')
                
                t_low, t_high = max(p_low, cond_low), min(p_high, cond_high)
                if t_low <= t_high:
                    next_intervals.append((t_low, t_high))
                    
                f_low, f_high = max(low, else_low), min(high, else_high)
                if f_low <= f_high:
                    next_intervals.append((f_low, f_high))
                    
        next_intervals.sort()
        merged = []
        for l, h in next_intervals:
            if not merged or l > merged[-1][1] + 1:
                merged.append((l, h))
            else:
                merged[-1] = (merged[-1][0], max(merged[-1][1], h))
        intervals = merged
        
    return sum(h - l + 1 for l, h in intervals)

print(count_starting_values(instructions, 2026))
