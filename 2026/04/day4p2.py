def valid(barcode: str, prefix_length: int) -> bool:
    n_b = len(barcode)
    symbols = [barcode[x] for x in range(prefix_length)]

    for i in range(n_b):
        sym_idx = i % prefix_length
        if barcode[i] != '?' and barcode[i] != symbols[sym_idx]:
            if symbols[sym_idx] == '?':
                symbols[sym_idx] = barcode[i]
            else:
                return False

    return True
            

def min_instructions(barcode: str) -> int:
    n_barcode = len(barcode)

    for i in range(n_barcode):
        if valid(barcode, i + 1):
            return i + 1

            
barcodes = open('input2.txt').read().splitlines()
barcode = ''.join(barcodes).strip()
print(min_instructions(barcode))