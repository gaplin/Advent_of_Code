def valid(barcode: str, intructions: str) -> bool:
    n_b = len(barcode)
    n_i = len(intructions)
    if n_i == 0:
        return False

    for i in range(n_b):
        if barcode[i] != '?' and intructions[i % n_i] != barcode[i]:
            return False

    return True
            

def min_instructions(barcode: str) -> str:
    symbols = {x for x in barcode}
    if '?' in symbols:
        symbols.remove('?')
    if len(symbols) == 0:
        return 'b'
    n_barcode = len(barcode)

    def rec(current: str, idx: int) -> str:
        if idx == n_barcode:
            return current if valid(barcode, current) else ''

        if barcode[idx] != '?':
            candidate = current + barcode[idx]
            if valid(barcode, candidate):
                return candidate

            return rec(candidate, idx + 1)

        min_length = ''
        for symbol in symbols:
            candidate = current + symbol
            if valid(barcode, candidate):
                return candidate
            rec_result = rec(candidate, idx + 1)
            if rec_result != '' and (min_length == '' or len(min_length) > len(rec_result)):
                min_length = rec_result

        return min_length

    return rec('', 0)
            
barcodes = open('input2.txt').read().splitlines()

result = 0
for barcode in barcodes:
    instructions = min_instructions(barcode)
    result += len(instructions)

print(result)