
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
        for l in range(1, min(x, y)+1):
            # here we know the 4 corners of the non rotated square
            for d in range(l):
                # br, tl, bl
                if grid[x-d][y] == grid[(x-l)+d][(y-l)] == grid[x-l][y-d] == grid[x][(y-l)+d] == "#":
                    num_trees += 1

print(num_trees)