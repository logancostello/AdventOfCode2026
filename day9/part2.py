from copy import deepcopy
from collections import defaultdict
def get_board():
    with open("input.txt", "r") as file:
        lines = file.read().split("\n")
        rows = len(lines)
        cols = len(lines[0])
        board = [["" for c in range(cols)] for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):
                board[r][c] = lines[r][c]
        return board

def print_board(board):
    # helper for debugging
    for row in board:
        print("".join(row))

def resolve_directions(directions):
    directions = sorted(list(directions))
    match directions:
        case ["d", "u"]:
            return "|"
        case ["d", "l"]:
            return "7"
        case ["d", "r"]:
            return "F"
        case ["l", "r"]:
            return "-"
        case ["l", "u"]:
            return "J"
        case ["r", "u"]:
            return "L"
    
def fill_board_with_known(board):
    options = defaultdict(set)
    forced = defaultdict(set)
    rows = len(board)
    cols = len(board[0])
    for r in range(rows):
        for c in range(cols):
            options[(r,c)] = set(["d", "l", "r", "u"])

            if r == 0:
                options[(r, c)].remove("u")
            elif r == rows - 1:
                options[(r, c)].remove("d")
            if c == 0:
                options[(r, c)].remove("l")
            elif c == cols - 1:
                options[(r, c)].remove("r")

    if board[0][0] != "#":
        board[0][0] = "F"
    if board[0][cols-1] != "#":
        board[0][cols-1] = "7"
    if board[rows-1][0] != "#":
        board[rows-1][0] = "L"
    if board[rows-1][cols-1] != "#":
        board[rows-1][cols-1] = "J"
    queue = set()
    for r in range(rows):
        for c in range(cols):
            if board[r][c] != ".":
                queue.add((r, c))
                options[(r, c)] = set()

    while queue:
        r, c = queue.pop()

        # this part is gross, sorry if anybody reads this
        if board[r][c] == "#":
            options[(r-1,c)].discard("d")
            options[(r+1,c)].discard("u")
            options[(r,c-1)].discard("r")
            options[(r,c+1)].discard("l")
        elif board[r][c] == "F":
            options[(r-1,c)].discard("d")
            options[(r,c-1)].discard("r")
            forced[(r+1,c)].add("u")
            forced[(r,c+1)].add("l")
        elif board[r][c] == "7":
            options[(r-1,c)].discard("d")
            options[(r,c+1)].discard("l")
            forced[(r+1,c)].add("u")
            forced[(r,c-1)].add("r")
        elif board[r][c] == "L":
            options[(r+1,c)].discard("u")
            options[(r,c-1)].discard("r")
            forced[(r-1,c)].add("d")
            forced[(r,c+1)].add("l")
        elif board[r][c] == "J":
            options[(r+1,c)].discard("u")
            options[(r,c+1)].discard("l")
            forced[(r-1,c)].add("d")
            forced[(r,c-1)].add("r")
        elif board[r][c] == "|":
            options[(r,c-1)].discard("r")
            options[(r,c+1)].discard("l")
            forced[(r-1,c)].add("d")
            forced[(r+1,c)].add("u")
        elif board[r][c] == "-":
            options[(r-1,c)].discard("d")
            options[(r+1,c)].discard("u")
            forced[(r,c-1)].add("r")
            forced[(r,c+1)].add("l")

        for nr, nc in [[r-1, c], [r+1, c], [r, c+1], [r, c-1]]:
            
            if nr < 0 or nc < 0 or nr >= rows or nc >= cols or board[nr][nc] != ".":
                continue
            f = forced[(nr,nc)]
            o = options[(nr,nc)]
            if len(f) == 2:
                board[nr][nc] = resolve_directions(f)
                queue.add((nr, nc))
            elif len(o) == 2:
                board[nr][nc] = resolve_directions(o)
                queue.add((nr, nc))


def is_full(board):
    for r in range(len(board)):
        for c in range(len(board[0])):
            if board[r][c] == ".":
                return False
    return True

def get_neighbors(char):
    match char:
        case "|":
            return [(1, 0), [-1, 0]]
        case "-":
            return [(0, 1), (0, -1)]
        case "F":
            return [(1, 0), (0, 1)]
        case "7":
            return [(1, 0), (0, -1)]
        case "L":
            return [(-1, 0), (0, 1)]
        case "J":
            return [(-1, 0), (0, -1)]

def get_num_connected_components(board):
    # either 0, 1, or >= 2
    # assume board is valid, but not necessarily full
    visited = set()
    num_components = 0
    for r in range(len(board)):
        for c in range(len(board[0])):
            if board[r][c] == "#" or board[r][c] == ".":
                continue
            if (r, c) not in visited and num_components > 0:
                return 2
            if (r, c) in visited:
                continue

            queue = set([(r,c)])
            while queue:
                x, y = queue.pop()
                visited.add((x, y))
                determined_neighbors = 0
                for dx, dy in get_neighbors(board[x][y]):
                    nx, ny = x+dx, y+dy
                    if board[nx][ny] != ".":
                        determined_neighbors += 1
                        if (nx, ny) not in visited:
                            queue.add((nx, ny))

            if determined_neighbors == 2:
                # the path connected to itself
                num_components += 1
    return num_components

def get_options(board, r, c):
    rows = len(board)
    cols = len(board[0])
    forced = set()
    blocked = set()

    # up
    if r > 0 and board[r-1][c] in ["|", "F", "7"]:
        forced.add("u")
    elif r == 0 or board[r-1][c] != ".":
        blocked.add("u")

    # down
    if r < rows - 1 and board[r+1][c] in ["|", "L", "J"]:
        forced.add("d")
    elif r == rows - 1 or board[r+1][c] != ".":
        blocked.add("d")

    # left
    if c > 0 and board[r][c-1] in ["-", "F", "L"]:
        forced.add("l")
    elif c == 0 or board[r][c-1] != ".":
        blocked.add("l")

    # right
    if c < cols - 1 and board[r][c+1] in ["-", "7", "J"]:
        forced.add("r")
    elif c == cols - 1 or board[r][c+1] != ".":
        blocked.add("r")

    if len(forced) > 2:
        return []

    result = []
    for d1, d2 in [("d", "u"), ("d", "l"), ("d", "r"), ("l", "r"), ("l", "u"), ("r", "u")]:
        if d1 in blocked or d2 in blocked:
            continue
        if not forced.issubset({d1, d2}):
            continue
        result.append(resolve_directions({d1, d2}))
    return result


def backtrack(board):
    if is_full(board):
        return get_num_connected_components(board) == 1


    for r in range(len(board)):
        for c in range(len(board[0])):
            if board[r][c] == ".":
                for option in get_options(board, r, c):
                    board[r][c] = option

                    board_copy = deepcopy(board)
                    fill_board_with_known(board_copy) # faster than just backtracking, since could be forced options
                    n_connected = get_num_connected_components(board_copy)
                    if n_connected > 1 or (n_connected == 1 and not is_full(board_copy)):
                        # creating a connected component is an issue unless you filled the board by doing so
                        board[r][c] = "."
                        continue

                    if backtrack(board_copy):
                        board[:] = board_copy
                        return True
                    board[r][c] = "."
                return False

def compute_cost(board):

    print_times = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13
    }
    cost = 0
    for r in range(len(board)):
        for c in range(len(board[0])):
            if board[r][c] in print_times.keys():
                cost += print_times[board[r][c]] * (1 + r + 1000 * c)
    return cost
   
board = get_board()
fill_board_with_known(board)

backtrack(board) # yes there is probably a faster way, but oh well

print(compute_cost(board))
