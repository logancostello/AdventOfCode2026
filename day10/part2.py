from collections import deque
import heapq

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
            print("".join(str(row)))
        print()

def get_distances(region):
    distances = [[-1 for c in row] for row in region]

    shelters = []
    for r in range(len(region)):
        for c in range(len(region[0])):
            if region[r][c] == "S":
                shelters.append((r, c))

    queue = deque([(r, c, 0) for r, c in shelters])
    visited = set()
    while queue:
        r, c, dist = queue.popleft()
        visited.add((r, c))
        distances[r][c] = dist

        for nr, nc in [(r-1,c), (r+1,c), (r,c-1), (r,c+1)]:
            if region[nr][nc] in [".", "@"] and (nr, nc) not in visited:
                queue.append((nr, nc, dist+1))

    return distances

def max_dist(distance_matrix, coords):
    return max([distance_matrix[r][c] for r, c in tuple(coords)])

def get_cost(region, distance_matrix):
    robot_coords = []
    for r in range(len(region)):
        for c in range(len(region[0])):
            if region[r][c] == "@":
                robot_coords.append((r, c))

    # queue: expected cost, cost so far, coords
    queue = [(max_dist(distance_matrix, robot_coords), 0, tuple(robot_coords))]
    visited = set()
    while queue:
        expected_cost, cost, coords = heapq.heappop(queue)
        if coords in visited:
            continue

        if max_dist(distance_matrix, coords) == 0:
            return cost

        visited.add(coords)

        for dr, dc in [(1,0), (0,1), (-1,0), (0,-1)]:
            new_coords = []
            for r, c in coords:
                nr, nc = r+dr, c+dc
                new_coords.append((nr, nc) if region[nr][nc] != "#" else (r, c))
            new_coords = tuple(new_coords)
            if new_coords not in visited:
                new_cost = cost + 1
                new_expected_cost = cost + max_dist(distance_matrix, new_coords)
                heapq.heappush(queue, (new_expected_cost, new_cost, new_coords))

regions = get_regions()
distance_matrices = [get_distances(region) for region in regions]

cost = 1
for region, distance_matrix in zip(regions, distance_matrices):
    cost *= get_cost(region, distance_matrix)
print(cost)    