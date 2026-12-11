"""Exact MST solver (Kruskal + union-find) for the make.fun MST Blitz.

Reads one graph from /input/<id>.in and writes the exact MST total weight
(or -1 when disconnected) to /output/<id>.out. The input/output directories
come from MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR when set (the process
driver passes its mounts that way), else /input and /output.

Input format: first line "n m", then m lines "u v w" (0-based vertices,
0 <= w < 2**62). Pure Python 3.13 standard library, deterministic, no
network. Speed comes from C-level parsing (bytes.split + map(int, ...)),
C-level ordering (list.sort with a bound __getitem__ key, so no edge
tuples are ever built), and an inline union-find with path halving and
union by size in the Kruskal loop.
"""

import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    # A connected graph needs at least n-1 edges.
    if m < n - 1:
        return -1
    # nums = [n, m, u0, v0, w0, u1, v1, w1, ...]
    u = nums[2::3]
    v = nums[3::3]
    w = nums[4::3]
    # Order edge indices by weight (C-level key extraction + int sort;
    # no edge tuples are built). Stable: ties keep file order, which is
    # irrelevant to the MST total.
    order = list(range(m))
    order.sort(key=w.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        a = u[i]
        b = v[i]
        # find(a) with path halving, inlined (loops fall out: both
        # finds return the same root, so the edge is skipped)
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        ra = a
        while parent[b] != b:
            parent[b] = parent[parent[b]]
            b = parent[b]
        rb = b
        if ra != rb:
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
            total += w[i]
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    if len(sys.argv) > 2:
        # Local run: main.py <infile> <outfile>
        with open(sys.argv[1], "rb") as f:
            data = f.read()
        ans = solve(data)
        with open(sys.argv[2], "w") as f:
            f.write(str(ans))
        return
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is not None:
        in_path = in_dir + "/" + in_name
        out_path = out_dir + "/" + in_name[:-3] + ".out"
        with open(in_path, "rb") as f:
            data = f.read()
        ans = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "w") as f:
            f.write(str(ans))
        return
    # Fallback for local runs: stdin -> stdout.
    ans = solve(sys.stdin.buffer.read())
    sys.stdout.write(str(ans))


if __name__ == "__main__":
    main()
