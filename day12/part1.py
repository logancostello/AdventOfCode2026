from itertools import combinations
from collections import deque

def get_rooms():
    with open("input.txt", "r") as file:
        room_strs = file.read().split("\n\n\n")
        rooms = {}
        for room_str in room_strs:
            name = room_str[6]
            recursive = room_str.split("\n\n")[1]
            mundane = room_str.split("\n\n")[2]
            recursive = [list(row) for row in recursive.split("\n")]
            mundane = [list(row) for row in mundane.split("\n")]
            rooms[name] = {"R": recursive, "M": mundane}
        return rooms

def bfs_mundane_cost(grid, frm, to):
    queue = deque([(frm[0], frm[1], 0)])
    visited = set()
    while queue:
        r, c, cost = queue.popleft()

        if (r, c) == to:
            return cost

        visited.add((r, c))

        for nr, nc in [(r-1, c), (r+1, c), (r, c-1), (r, c+1)]:
            if nr < 0 or nc < 0 or nr >= len(grid) or nc >= len(grid):
                continue
            if (nr, nc) in visited or grid[nr][nc] == "#":
                continue
            queue.append((nr, nc, cost + 1))

    return -1 

def get_side_range(side, n):
    if side == "L":
        return [(i, 0) for i in range(n)]
    if side == "R":
        return [(i, n-1) for i in range(n)]
    if side == "T":
        return [(0, i) for i in range(n)]
    if side == "B":
        return [(n-1, i) for i in range(n)]

def is_on_side(side, grid_size, r, c):
    if side == "R":
        return c == grid_size - 1
    if side == "L":
        return c == 0
    if side == "T":
        return r == 0
    if side == "B":
        return r == grid_size - 1

def get_other_sides(side):
    sides = set(["R", "L", "T", "B"])
    return list(sides - set([side]))

def move_to_side(side, r, c):
    if side == "T":
        return (r-1, c)
    if side == "B":
        return (r+1, c)
    if side == "L":
        return (r, c-1)
    if side == "R":
        return (r, c+1)

def opposite_side(side):
    if side == "T":
        return "B"
    if side == "B":
        return "T"
    if side == "L":
        return "R"
    if side == "R":
        return "L"

def bfs_recursive_cost(grid, recursive_level, frm_side, to_side):
    n = len(grid)

    for row, col in get_side_range(frm_side, n):
        queue = deque([(frm_side, row, col, 0)])
        visited = set()
        while queue:
            side, r, c, cost = queue.popleft()

            if is_on_side(to_side, n, r, c) and to in costs[(grid[r][c], recursive_level-1, side)].keys():
                return cost + costs[(grid[r][c], recursive_level-1, side)][to]

            visited.add((r, c))

            # add neighbors to the queue
            for other_side in get_other_sides(side):
                if other_side not in costs[(grid[r][c], recursive_level-1, side)].keys():
                    continue
                nr, nc = move_to_side(other_side, r, c)
                lower_cost = costs[(grid[r][c], recursive_level-1, side)][other_side]

                if nr < 0 or nc < 0 or nr >= n or nc >= n or (nr, nc) in visited:
                    continue

                queue.append((opposite_side(other_side), nr, nc, cost + lower_cost + 1))
    return -1

# observation:
# based on the example, it seems there is either 0 or 1 way to 
# get from one side to the other, no matter the levels of recursion

rooms = get_rooms()
costs = {} # (room, recursion level, start side, idx) -> (end side, idx) -> cost
# (room, recursion level, start side) -> (start side idx, {(end side) -> (end side idx, cost)})

# start by getting the mundane costs
for room in rooms.keys():
    mundane = rooms[room]["M"]
    n = len(mundane)
    mid = n // 2
    sides = {
        "L": (mid, 0),
        "R": (mid, n-1),
        "T": (0, mid),
        "B": (n-1, mid) 
    }
    for side in sides.keys():
        costs[(room, 0, side)] = {}
    for frm, to in list(combinations(sides.keys(), 2)):
        cost = bfs_mundane_cost(mundane, sides[frm], sides[to])
        if cost != -1:
            costs[(room, 0, frm)][to] = cost
            costs[(room, 0, to)][frm] = cost

# now get all the recursive costs
sides = ["L", "R", "T", "B"]
for recursive_level in range(1, 10):
    for room in rooms.keys():
        recursive = rooms[room]['R']

        for side in sides:
            costs[(room, recursive_level, side)] = {}

        for frm, to in list(combinations(sides, 2)):
            cost = bfs_recursive_cost(recursive, recursive_level, frm, to)

            if cost != -1:
                costs[(room, recursive_level, frm)][to] = cost
                costs[(room, recursive_level, to)][frm] = cost

print(costs[("T", 9, "L")]["R"])