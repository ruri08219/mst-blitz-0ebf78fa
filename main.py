"""Minimum Spanning Tree Blitz — exact MST solver (Kruskal).

Reads one graph from /input/<id>.in (the only file in /input) and writes
the exact total weight of its minimum spanning tree to /output/<id>.out,
or -1 when the graph is not connected.

Input format: first line n m; then m lines, each u v w (0-based vertices,
integer weight 0 <= w < 2**62). A graph of one vertex is connected (answer 0).
Weights and answers are exact integers (answers can pass 2**63); no floats.

Python 3.13, standard library only.
"""

import os


def main():
    names = os.listdir("/input")
    name = names[0]
    cid = name[:-3] if name.endswith(".in") else name
    with open("/input/" + name, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        ans = 0
    elif m < n - 1:
        # A connected graph on n vertices needs at least n - 1 edges.
        ans = -1
    else:
        # Edges as (weight, u, v) triples, sorted by weight. The three
        # slices are built at C speed; sorting tuples is C speed too.
        edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
        # The flat int list (up to ~300k ints) is no longer needed; drop it
        # before the hot loop so it does not sit in memory during Kruskal.
        del nums
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            if u == v:
                # A loop can never join a spanning tree.
                continue
            # Find root of u, with path halving, inlined.
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            ru = u
            # Find root of v, with path halving, inlined.
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if ru == v:
                continue
            # Union by size: attach the smaller tree under the larger.
            if size[ru] < size[v]:
                ru, v = v, ru
            parent[v] = ru
            size[ru] += size[v]
            total += w
            taken += 1
            if taken == need:
                break
        ans = total if taken == need else -1

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + cid + ".out", "w") as f:
        f.write(str(ans) + "\n")


main()
