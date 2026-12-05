def get_barcodes():
    with open("input.txt", "r") as file:
        contents = file.read()
        barcodes = contents.split("\n")
        return barcodes

# there are repeats, so cache answers

# barcodes are fairly short (max length 8?)

# instruction length is at least the number of unique colors

# do you actually need to know the full instruction to know the length?
# no, just see if things contract at each place

def get_instruction_len(barcode):
    required_chars = list(set(barcode) - set("?"))
    if len(required_chars) == 0:
        return 1
    for l in range(len(required_chars), 9):
        is_min_length = True
        for pos in range(l):
            required = set()
            while pos < len(barcode):
                required.add(barcode[pos])
                pos += l
            required -= set("?")
            if len(required) > 1:
                is_min_length = False
                break

        if is_min_length:
            return l
    
barcodes = get_barcodes()
cache = {}
total_instructions = 0

for barcode in barcodes:
    if barcode not in cache:
        cache[barcode] = get_instruction_len(barcode)

    total_instructions += cache[barcode]

print(total_instructions)

