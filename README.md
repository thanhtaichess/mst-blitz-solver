# MST Blitz Solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/thanhtaichess/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/thanhtaichess/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
<sub>Entered on [make.fun](https://make.fun/?ref=d4cwrxfn&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>

Exact minimum spanning tree weight in pure Python 3.13 (standard library only).

`main.py` reads the single `.in` file in `MAKEFUN_INPUT_DIR` (fallback `/input`) and writes the answer to the matching `.out` file in `MAKEFUN_OUTPUT_DIR` (fallback `/output`): the total weight of a minimum spanning tree, or `-1` when the graph is not connected.

Method: Kruskal's algorithm. Each edge `(u, v, w)` is packed into one integer `(w << 32) | (u << 16) | v`, so sorting the packed list orders edges by weight with plain integer comparisons. Union-find is iterative with path halving and union by size, and the scan stops as soon as `n - 1` edges are taken. Weights and the total are Python integers, so answers past 2^63 stay exact; loops and repeated edges are handled naturally.
