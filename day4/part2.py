def get_barcode():
    with open("input.txt", "r") as file:
        contents = file.read()
        barcode = "".join([c for c in contents if c != "\n"])
        return barcode


def get_instruction_len(barcode):
    required_chars = list(set(barcode) - set("?"))
    if len(required_chars) == 0:
        return 1
    for l in range(6, len(barcode)):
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
    
barcode = get_barcode()

total_instructions = get_instruction_len(barcode)

print(total_instructions)

