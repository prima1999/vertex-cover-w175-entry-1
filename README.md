# vertex-cover-w175-entry-1

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/prima1999/vertex-cover-w175-entry-1/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/prima1999/vertex-cover-w175-entry-1/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for batches of up to 64 graphs with up to 40 vertices each, in pure Python with bitmask adjacency. Each answer is the vertex count minus the size of a maximum independent set, summed over connected components. Sparse components use branch-and-reduce with degree-0/1 reductions and degree-2 folding, branching on a maximum-degree vertex; denser components use a maximum-clique search on the complement graph with greedy coloring bounds. A minimum-degree greedy independent set seeds the lower bound in both searches, and moderately sparse graphs are renumbered by degree so the searches meet easy vertices first. Duplicate and reversed edge lines collapse into the same adjacency bits, so repeated edges cost nothing.

## Run it

```sh
python3 -P -s main.py
```

The program reads the batch file from the input directory (`MAKEFUN_INPUT_DIR`, default `/input`) and writes one cover size per line to the matching file in the output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
