def get_instructions():
    with open("input.txt", "r") as file:
        lines = file.read().split('\n')
        instructions = {}
        for line in lines:
            location, instruction = line.split(" ", 1)
            instructions[location] = instruction
        return instructions

coords = {}
def resolve_coords(location):
    if location in coords:
        return coords[location]

    instruction = instructions[location]
    match instruction.replace(",", " ").split():
        case ["is", "at", x, y]:
            x = int(x)
            y = int(y)
        case ["is", "between", a, "and", b]:
            ax, ay = resolve_coords(a)
            bx, by = resolve_coords(b)
            x = (ax + bx) // 2
            y = (ay + by) // 2
        case ["is", xtrans, ytrans, "from", other]:
            ox, oy = resolve_coords(other)
            x = ox + int(xtrans)
            y = oy + int(ytrans)
        case _:
            raise ValueError("Invalid match case")
    coords[location] = (x, y)
    return (x, y)

instructions = get_instructions()
shovel_coords = resolve_coords("SHOVEL")
print(shovel_coords)