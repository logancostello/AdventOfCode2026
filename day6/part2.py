from collections import defaultdict
from collections import deque
import math

def get_edges():
    with open("input.txt", "r") as file:
        contents = file.read()
        lines = contents.split("\n")

        edges = defaultdict(set)
        for line in lines:
            ids = line.replace("-", ",").split(",")
            a = ids[0]
            for b in ids[1:]:
                edges[a].add(b)
                edges[b].add(a)

        return edges

def get_min_path(a, b):
    visited = set([a])
    parent = {a: None}
    queue = deque([a])
    while queue:
        x = queue.popleft()
        if x == b:
            break
        for y in edges[x]:
            if y not in visited:
                parent[y] = x
                visited.add(y)
                queue.append(y)

    backtrack = b
    path = []
    while backtrack:
        path = [backtrack] + path
        backtrack = parent[backtrack]

    return path

def is_clockwise(x1, y1, x2, y2, x3, y3):
    # cross product of the slopes to give orientation
    val = ((y2 - y1) * (x3 - x2)) - ((x2 - x1) * (y3 - y2))
    if val > 0:
        return True
    else:
        return False

# put a corner in the corner of the grid
# then assign coordinates based on that
# rotate and flip as needed

# its the differences in coords that matter, not the raw numbers

edges = get_edges()
ids = edges.keys()
corners = [id for id in ids if len(edges[id]) == 2]
sidelen = math.floor(math.sqrt(len(ids)))

grid = [[-1 for _ in range(sidelen)] for _ in range(sidelen)]

# place the top row and left column
topleft = 0
topright = 1
bottomleft = 2
bottomright = 3

top_path = get_min_path(corners[topleft], corners[topright])
left_path = get_min_path(corners[topleft], corners[bottomleft])

if len(top_path) != sidelen:
    temp = bottomright
    bottomright = topright
    topright = temp
    top_path = get_min_path(corners[topleft], corners[topright])

elif len(left_path) != sidelen:
    temp = bottomright
    bottomright = bottomleft
    bottomleft = temp
    left_path = get_min_path(corners[topleft], corners[bottomleft])

placed = set()
for i in range(sidelen):
    placed.add(top_path[i])
    placed.add(left_path[i])
    grid[0][i] = top_path[i]
    grid[i][0] = left_path[i]

# place all other ids
for r in range(1, sidelen):
    for c in range(1, sidelen):
        grid[r][c] = list((edges[grid[r-1][c]] & edges[grid[r][c-1]]) - placed)[0]
        placed.add(grid[r][c])

# get the coords for 1, 2, 3, and 2026
important_ids = ["1", "2", "3", "2026"]
coords = {}
center = sidelen // 2
for r in range(sidelen):
    for c in range(sidelen):
        if grid[r][c] in important_ids:
            coords[grid[r][c]] = (r-center, c-center)

# flip the grid if orientations are opposite
if is_clockwise(
    coords["1"][0], coords["1"][1], 
    coords["2"][0], coords["2"][1], 
    coords["3"][0], coords["3"][1]
    ) != is_clockwise(47, 30, 29, 59, 56, 45):
    # need to flip 
    for id in important_ids:
        coords[id] = (coords[id][0], -coords[id][1])

# rotate until you get there
while (coords["1"][0] - coords["2"][0] != 47 - 29) or (coords["1"][1] - coords["2"][1] != 30 - 59):
    for id in important_ids:
        coords[id] = (coords[id][1], -coords[id][0])

# apply final translation
x_trans = 47 - coords["1"][0]
y_trans = 30 - coords["1"][1]
for id in important_ids:
    coords[id] = (coords[id][0] + x_trans, coords[id][1] + y_trans)

assert coords["1"] == (47, 30)
assert coords["2"] == (29, 59)
assert coords["3"] == (56, 35)

print(coords["2026"])