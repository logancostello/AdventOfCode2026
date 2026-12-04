
def get_program():
    with open("input.txt", "r") as file:
        program = file.read()
        return program

sort_score = {
    "r": 0,
    "v": 1,
    "b": 2,
    "g": 3,
    "y": 4,
    "o": 5,
}

waypoint_mapping = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}


program = get_program()
program = list(program)
program.sort(key = lambda x: sort_score[x])
current = "r"
total_distance = 0
for waypoint in program:
    dist = waypoint_mapping[waypoint] - waypoint_mapping[current]
    if dist <= 0:
        dist += 6
    total_distance += dist
    current = waypoint
print(total_distance)