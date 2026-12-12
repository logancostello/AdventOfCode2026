def get_instructions():
    with open("input.txt", "r") as file:
        instructions = file.read().split("\n")
        return instructions

def apply_instruction(instruction, acc):
    match instruction.split():
        case ["acc", "=", "acc", "+", x]:
            return acc + int(x)
        case ["acc", "=", x, "-", "acc"]:
            return int(x) - acc
        case ["acc", "=", "acc", "+", x, "if", "acc", ">", y]:
            return acc + int(x) if acc > int(y) else acc
        case ["acc", "=", "acc", "+", x, "if", "acc", "<", y]:
                return acc + int(x) if acc < int(y) else acc
        case ["acc", "=", x, "-", "acc", "if", "acc", ">", y]:
            return int(x) - acc if acc > int(y) else acc
        case ["acc", "=", x, "-", "acc", "if", "acc", "<", y]:
            return int(x) - acc if acc < int(y) else acc

instructions = get_instructions()
acc = [412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507
]

for a in acc:
    x = a
    for instruction in instructions:
        a = apply_instruction(instruction, a)
    print(x, a)
