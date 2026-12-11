# Minimum Spanning Tree Blitz — Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/sw897636-web/minimum-spanning-tree-blitz-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/sw897636-web/minimum-spanning-tree-blitz-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact minimum spanning tree solver in Python 3.13 (standard library only),
built for the [Minimum Spanning Tree Blitz bounty on make.fun](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## The task

Read one undirected weighted graph and write the total weight of its minimum
spanning tree, or `-1` when the graph is not connected. A graph of one vertex
is connected and its answer is `0`.

- `1 <= n <= 50,000` vertices, `0 <= m <= 100,000` edges
- weights `0 <= w < 2^62`; the answer can pass 2^63 (about 9.1e22) and is
  written out in full, with exact Python integers — never floats, never
  64-bit truncation
- loops and parallel edges are allowed; equal weights are common

## How it runs

The entry is `main.py` at the repository root. Entries read a file and write
a file — standard input and output are **not** used. For each test the program
reads the single case in `/input/<id>.in` (discovering the id from the
directory listing) and writes its answer to `/output/<id>.out`.

## Speed design

Every hidden test has a 1.05–1.28 s wall-time cap (interpreter start included),
and among entries that pass all 8 hidden tests the least CPU time wins, so
the solver is tuned for constant factors, not just asymptotics:

- **One read, one split.** The whole file is read once as bytes and split a
  single time; `map(int, ...)` parses the tokens in C.
- **Packed-integer sort.** Each edge is packed into one Python int
  `(w << 34) | (u << 17) | v` and the flat list of ints is sorted — measured
  faster than sorting `(w, u, v)` tuples on the practice test (median 0.149 s
  vs 0.180 s for the tuple version). The packing is collision-free: `w` uses
  62 bits, `u` and `v` 17 bits each (`n <= 50,000 < 131,072`), so the vertex
  fields stay exact even past 65,536 vertices.
- **Single-array union-find.** One list holds negative sizes at roots;
  iterative find with path halving, union by size, all inlined in the
  Kruskal loop — no per-edge function calls.
- **Early stop.** The loop breaks the instant `taken == n - 1`; only
  successful unions are counted, so loops and parallel edges can never fake
  completion.
- **One write.** The answer goes out as a single bytes object.

## Local verification

`grade-local --driver process` on the kit's 7 public examples: all pass.
Practice test (`p1-practice`, 17,600 vertices / 50,600 edges, cap 1.5 s):
median **0.149 s** over 7 runs after the 17-bit packing revision (0.153 s
before it — within run-to-run noise); two runs produce byte-identical output.
Self-made rule-limit inputs, cross-checked against an independent Prim
implementation: 50,000 vertices / 100,000 edges (0.308 s), dense 390-vertex
case (0.176 s), long chain of 49,800 vertices (0.172 s), star of 39,600
vertices (0.161 s), weights 1/2/3 only (0.209 s) — all correct, all well
inside the caps.

## License

MIT — see [LICENSE](LICENSE).
