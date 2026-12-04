from collections import Counter
import heapq
import math

def get_ids():
    with open("input.txt", "r") as file:
        ids = file.read()
        return [int(id) for id in ids.split("\n")]

ids = get_ids()
counts = Counter(ids)
heap = []


for id, count in counts.items():

    if len(heap) < 3:
        heapq.heappush(heap, (-count, id))

    elif heap[0][0] < -count:
        heapq.heappop(heap)
        heapq.heappush(heap, (-count, id))

ans = math.prod([id for _, id in heap])
print(ans)
