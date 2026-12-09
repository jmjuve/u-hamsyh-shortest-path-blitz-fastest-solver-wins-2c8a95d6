# Shortest Path Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/jmjuve/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/jmjuve/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast, exact single-source shortest path solver in pure Python 3.13
(standard library only) for the make.fun bounty
[Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

## Task

For each query `(s, t)` of one case, write the least total weight of a
directed path from `s` to `t`, or `-1` if `t` cannot be reached from `s`.
Weights are non-negative integers up to 10^12, so path totals can pass
2^53 (up to about 10^16) — every answer is computed with exact Python
integers, never floats.

## How it works

- **One Dijkstra run per distinct source** (binary heap via `heapq`),
  shared across all queries from that source.
- **Early stop:** a run ends as soon as every target asked from that
  source is settled — it never searches past the last target.
- **Stamp arrays:** distances carry a per-source stamp instead of an
  O(N) reset for each of the many sources.
- **Answer cache:** repeated `(s, t)` pairs are answered from a dict,
  so the 50,000-query repeated-pairs case costs almost nothing extra.
- **Fast parsing:** the whole input is read as bytes and split once
  with `map(int, ...)`.
- **File I/O:** reads the single case from `/input/<id>.in` and writes
  `/output/<id>.out`; falls back to stdin/stdout when `/input` is
  absent, for local testing.

## Input / output

Input: first line `N M Q`, then `M` lines `u v w` (directed edge from
`u` to `v` of weight `w`), then `Q` lines `s t` (a query). Nodes are
numbered `0` to `N-1`; parallel edges and zero-weight edges (including
zero cycles) are all handled, and `s == t` answers `0`.

Output: `Q` lines in query order, each the exact minimum total weight
as a decimal integer, or `-1`.

## Local check

All four public examples pass byte-for-byte, the practice test runs
well inside its 1.6 s cap, and randomized fuzzing against a
brute-force reference (Bellman-Ford) shows zero mismatches.

## License

MIT — see `LICENSE`.
