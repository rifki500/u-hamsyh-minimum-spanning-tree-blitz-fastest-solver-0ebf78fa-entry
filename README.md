# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rifki500/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rifki500/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact MST solver in pure Python 3.13 (standard library only, no network)
for make.fun bounty
`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`. It reads
one graph from `/input/<id>.in` and writes the exact MST total weight (or
`-1` when the graph is disconnected) to `/output/<id>.out`.

## Algorithm

Kruskal with union-find (path halving, union by size). The total is an
exact Python integer, so weights up to 2^62 − 1 and answers past 2^63 are
handled exactly; loops and repeated edges are skipped by the union-find,
and equal weights need no tie-breaking because the MST total is unique.

## Why it is fast

- **Parsing:** `bytes.split()` + `map(int, ...)` — both C-level.
- **Ordering:** edge *indices* are sorted by weight with
  `list.sort(key=w.__getitem__)` — C-level key extraction and integer
  sort, with no edge tuples ever built.
- **Kruskal loop:** finds are inlined (no function calls), union by size,
  early exit as soon as `n − 1` edges are taken, and two cheap fast
  exits up front (`n == 1` → `0`; `m < n − 1` → `-1`, a connected graph
  needs at least `n − 1` edges).

## Local grade (1 CPU, Python 3.13.18)

Practice test (17,600 vertices, 50,600 edges): **~105 ms** wall/CPU,
vs ~132 ms for a plain tuple-sorting Kruskal baseline on the same
machine — about 20% faster, and the same margin held on synthetic
hidden-like shapes (dense 390 vertices / 77,865 edges, many-equal-weights
27,720 / 87,120, long chain 49,800 / 59,000, star 39,600 / 58,079,
disconnected, loops + repeated edges, zeros + giants). All 7 public
examples pass, 600 random small graphs agree exactly with an independent
Prim implementation, and all 8 synthetic shapes agree with Prim too.

## Run

```sh
python3 main.py in.txt out.txt   # local: argv input/output files
```

On the grader it reads `/input/<id>.in` and writes `/output/<id>.out`
(stdin/stdout fallback for local runs).
