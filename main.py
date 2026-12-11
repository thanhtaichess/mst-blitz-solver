"""Minimum spanning tree weight by Kruskal's algorithm.

Reads the single .in file in MAKEFUN_INPUT_DIR (fallback /input) and
writes the answer to the matching .out file in MAKEFUN_OUTPUT_DIR
(fallback /output): the exact total weight of a minimum spanning tree,
or -1 when the graph is not connected.

Edges are packed into single integers (w << 32 | u << 16 | v; vertex
numbers are below 65536), so sorting the packed list orders edges by
weight with plain integer comparisons and no tuple overhead. Union-find
uses iterative path halving and union by size. Weights and the total
are Python integers, so answers past 2**63 stay exact.
"""

import os


def solve(data):
    nl = data.find(b"\n")
    head = data if nl < 0 else data[:nl]
    n, m = map(int, head.split())
    if n == 1:
        return 0
    if m < n - 1:
        return -1

    ints = list(map(int, data.split()))
    # Pack each edge (u, v, w) into one int ordered first by w. Loops
    # can never join a tree, so drop them here instead of sorting and
    # scanning them later (measured faster on the practice case).
    edges = sorted(
        (w << 32) | (u << 16) | v
        for u, v, w in zip(ints[2::3], ints[3::3], ints[4::3])
        if u != v
    )
    del ints, data

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answer = solve(data)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
