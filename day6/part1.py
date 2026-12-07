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


# there are 4 corners a, b, c, d with 2 edges
# can find middle of path from a -> b and c -> d
# then can find middle of path from the two middles

edges = get_edges()
ids = edges.keys()
corners = [id for id in ids if len(edges[id]) == 2]
sidelen = math.floor(math.sqrt(len(ids)))

path_1 = get_min_path(corners[0], corners[1])
if len(path_1) == sidelen:
    path_2 = get_min_path(corners[2], corners[3])
else:
    path_1 = get_min_path(corners[0], corners[2])
    path_2 = get_min_path(corners[1], corners[3])

m1 = path_1[sidelen // 2]
m2 = path_2[sidelen // 2]

path_3 = get_min_path(m1, m2)
middle = path_3[sidelen // 2]
print(middle)