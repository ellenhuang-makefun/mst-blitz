import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()

it = iter(map(int, data.split()))
n = next(it)
m = next(it)
need = n - 1
# Pack each edge into one int: weight in the high bits, then the two
# endpoints (each below 65536). Sorting plain ints beats sorting tuples,
# and the weight is recovered with a shift only for edges that join.
edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
edges.sort()

parent = list(range(n))
size = [1] * n
total = 0
taken = 0

for key in edges:
    u = (key >> 16) & 65535
    v = key & 65535
    while parent[u] != u:
        parent[u] = parent[parent[u]]
        u = parent[u]
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    if u != v:
        if size[u] < size[v]:
            u, v = v, u
        parent[v] = u
        size[u] += size[v]
        total += key >> 32
        taken += 1
        if taken == need:
            break

answer = total if taken == need else -1
out = "/output/" + name[:-3] + ".out" if name.endswith(".in") else "/output/" + name + ".out"
with open(out, "w") as f:
    f.write(str(answer))
    f.write("\n")
