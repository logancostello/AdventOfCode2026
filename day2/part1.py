
def get_program():
    with open("input.txt", "r") as file:
        program = file.read()
        return program

waypoint_mapping = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

# r to o = 1 | (o - r)
# y to v = 3 | (v - y)
# v to r = 1 | (r - v) + 6
# r to r = 6 | (r - r) + 6

# subtract, then if negative, add 6

program = get_program()
current = "r"
total_distance = 0
for waypoint in program:
    dist = waypoint_mapping[waypoint] - waypoint_mapping[current]
    if dist <= 0:
        dist += 6
    total_distance += dist
    current = waypoint
print(total_distance)