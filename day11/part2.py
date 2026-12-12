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

# def get_input_options(instruction, output):
#     inputs = []
#     match instruction.split():
#         case ["acc", "=", "acc", "+", x]:
#             inputs.append(output - int(x))
#         case ["acc", "=", x, "-", "acc"]:
#             inputs.append(int(x) - output)
#         case ["acc", "=", "acc", "+", x, "if", "acc", ">", y]:
#             if output <= int(y):
#                 inputs.append(output)
#             if output - int(x) > int(y):
#                 inputs.append(output - int(x))
#         case ["acc", "=", "acc", "+", x, "if", "acc", "<", y]:
#             if output >= int(y):
#                 inputs.append(output)
#             if output - int(x) < int(y):
#                 inputs.append(output - int(x))
#         case ["acc", "=", x, "-", "acc", "if", "acc", ">", y]:
#             if output <= int(y):
#                 inputs.append(output)
#             if int(x) - output > int(y):
#                 inputs.append(int(x) - output)
#         case ["acc", "=", x, "-", "acc", "if", "acc", "<", y]:
#             if output >= int(y):
#                 inputs.append(output)
#             if int(x) - output < int(y):
#                 inputs.append(int(x) - output)
#     return inputs

def get_input_ranges(instruction, output_ranges):
    input_ranges = []
    match instruction.split():
        case ["acc", "=", "acc", "+", x]:
            for start, end in output_ranges:
                input_ranges.append((start - int(x), end - int(x)))
        case ["acc", "=", x, "-", "acc"]:
            for start, end in output_ranges:
                input_ranges.append((int(x) - end + 1, int(x) - start + 1))

        case ["acc", "=", "acc", "+", x, "if", "acc", "<", y]:
            for start, end in output_ranges:
                if start >= int(y):
                    # full range misses the condition
                    input_ranges.append((start, end))
                elif end > int(y):
                    # partial range misses the condition
                    input_ranges.append((int(y), end))

                if end <= int(y) + int(x):
                    # full range hits the condition
                    input_ranges.append((start - int(x), end - int(x)))
                elif start < int(y) + int(x):
                    # partial range hits the condition
                    input_ranges.append((start - int(x), int(y)))

        case ["acc", "=", "acc", "+", x, "if", "acc", ">", y]:
            for start, end in output_ranges:
                if end - 1 <= int(y):
                    # full range misses the condition
                    input_ranges.append((start, end))
                elif start <= int(y):
                    # partial range misses the condition
                    input_ranges.append((start, int(y) + 1))

                if start > int(y) + int(x):
                    # full range hits the condition
                    input_ranges.append((start - int(x), end - int(x)))
                elif end - 1 > int(y) + int(x):
                    # partial range hits the condition
                    input_ranges.append((int(y) + 1, end - int(x)))

        case ["acc", "=", x, "-", "acc", "if", "acc", "<", y]:
            for start, end in output_ranges:
                if start >= int(y):
                    # full range misses the condition
                    input_ranges.append((start, end))
                elif end > int(y):
                    # partial range misses the condition
                    input_ranges.append((int(y), end))

                if start > int(x) - int(y):
                    # full range hits the condition
                    input_ranges.append((int(x) - end + 1, int(x) - start + 1))
                elif end - 1 > int(x) - int(y):
                    # partial range hits the condition
                    input_ranges.append((int(x) - end + 1, int(y) - 1))

        case ["acc", "=", x, "-", "acc", "if", "acc", ">", y]:
            for start, end in output_ranges:
                if end - 1 <= int(y):
                    # full range misses the condition
                    input_ranges.append((start, end))
                elif start <= int(y):
                    # partial range misses the condition
                    input_ranges.append((start, int(y) + 1))

                if end <= int(x) - int(y):
                    # full range hits the condition
                    input_ranges.append((int(x) - end + 1, int(x) - start + 1))
                elif start < int(x) - int(y):
                    # partial range hits the condition
                    input_ranges.append((int(y) + 1, int(x) - start + 1))

                # if start > int(x) - int(y):
                #     # full range hits the condition
                #     input_ranges.append((int(x) - start, int(x) - end))
                # elif end - 1 > int(x) - int(y):
                #     # partial range hits the condition
                #     input_ranges.append((int(y) + 1, int(x) - end))


    # combine overlapping ranges
    input_ranges.sort()
    combined_input_ranges = []
    for start, end in input_ranges:
        if len(combined_input_ranges) == 0:
            combined_input_ranges.append((start, end))

        elif start <= combined_input_ranges[-1][1]:
            prior_start, _ = combined_input_ranges.pop()
            combined_input_ranges.append((prior_start, end))

        else:
            combined_input_ranges.append((start, end))

    return combined_input_ranges

instructions = get_instructions()
output_ranges = [(2026, 2027)]

for instruction in instructions[::-1]:
    output_ranges = get_input_ranges(instruction, output_ranges)

# for instruction in instructions[::-1]:
#     print(instruction)
#     print(sorted(outputs))
#     print(len(outputs))
#     print()
#     inputs = []
#     for output in outputs:
#         inputs += get_input_options(instruction, output)
#     outputs = list(set(inputs))
# print(len(outputs))

total = sum([y - x for x, y in output_ranges])
print(total)

