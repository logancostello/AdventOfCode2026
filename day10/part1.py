from collections import deque

def get_regions():
    with open("input.txt", "r") as file:
        regions_str = file.read().split("\n\n")

        regions = []
        for region_str in regions_str:
            region = []
            for region_line in region_str.split("\n"):
                region.append([char for char in region_line])
            regions.append(region)
        return regions

def print_regions(regions):
    # helper
    for region in regions:
        for row in region:
            print("".join(row))
        print()

def get_cost(region):
    robot_coords = []
    for r in range(len(region)):
        for c in range(len(region[0])):
            if region[r][c] == "@":
                robot_coords.append((r, c))

    # robots appear separated into their own space, so safe to do one at a time
    sum_cost = 0
    for row, col in robot_coords:
        queue = deque([(row, col, 0)])
        visited = set()
        while queue:
            r, c, cost = queue.popleft()
            visited.add((r, c))

            if region[r][c] == "S":
                sum_cost += cost
                break

            for nr, nc in [(r-1,c), (r+1,c), (r,c-1), (r,c+1)]:
                if region[nr][nc] in [".", "S"] and (nr, nc) not in visited:
                    queue.append((nr, nc, cost+1))
    return sum_cost

regions = get_regions()

cost = 1 
for region in regions:
    cost *= get_cost(region)
print(cost)