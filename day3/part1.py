
def get_grid():
    with open("input.txt", "r") as file:
        contents = file.read()
        rows = contents.split("\n")
        grid = [[c for c in row] for row in rows]
        return grid

# O(n^2) to just read the grid
# O(n) to check for all square with bottom right in some i, j
# O(n^3) to get all squares        

grid = get_grid()
n = len(grid)
num_trees = 0
for y in range(1, n):
    for x in range(1, n):
        if grid[x][y] == ".":
            continue

        for d in range(1, min(x, y)+1):
            if grid[x-d][y] == "#" and grid[x][y-d] == "#" and grid[x-d][y-d] == "#":
                num_trees += 1

print(num_trees)