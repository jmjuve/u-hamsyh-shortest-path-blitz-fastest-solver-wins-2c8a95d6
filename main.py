#!/usr/bin/env python3
"""Shortest Path Blitz: exact Dijkstra per distinct source.

Reads one case (N M Q, M directed edges u v w, Q queries s t) and writes
one exact integer answer per query: the least total weight of a directed
path from s to t, or -1 when t is unreachable. Weights are non-negative
integers up to 10**12, so all arithmetic stays in exact Python ints --
never floats. Speed tricks: one Dijkstra run per distinct source, early
stop as soon as that source's targets are all settled, stamp arrays so
no O(N) reset per source, and an answer cache keyed by (s, t) pair.

File I/O: reads the single case file in /input and writes
/output/<id>.out. Falls back to stdin/stdout when /input is absent,
so the same file can be tested locally.
"""

import os
import sys
from heapq import heappop, heappush


def solve_from_bytes(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n = nums[0]
    m = nums[1]
    q = nums[2]
    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))
    # Group queries by source; remember each query's output slot.
    by_src = {}
    answers = [None] * q
    cache = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        key = (s, t)
        hit = cache.get(key)
        if hit is not None:
            answers[qi] = hit
            continue
        if s == t:
            answers[qi] = "0"
            cache[key] = "0"
            continue
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(qi, t)]
        else:
            lst.append((qi, t))
    # One Dijkstra run per distinct source, stamped distance arrays.
    dist = [0] * n
    seen = [0] * n
    mark = 0
    push = heappush
    pop = heappop
    for s, qlist in by_src.items():
        mark += 1
        # targets still unsettled for this source -> query slots asking them
        pending = {}
        for qi, t in qlist:
            slots = pending.get(t)
            if slots is None:
                pending[t] = [qi]
            else:
                slots.append(qi)
        remaining = len(pending)
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        while heap and remaining:
            d, u = pop(heap)
            if seen[u] != mark or d != dist[u]:
                continue
            slots = pending.pop(u, None)
            if slots is not None:
                ans = str(d)
                remaining -= 1
                for qi in slots:
                    answers[qi] = ans
                cache[(s, u)] = ans
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    push(heap, (nd, v))
        if remaining:
            for t, slots in pending.items():
                for qi in slots:
                    answers[qi] = "-1"
                cache[(s, t)] = "-1"
    return "\n".join(answers) + "\n"


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join("/input", name), "rb") as f:
            data = f.read()
        out = solve_from_bytes(data)
        os.makedirs("/output", exist_ok=True)
        base = name[:-3] if name.endswith(".in") else name
        with open(os.path.join("/output", base + ".out"), "wb") as f:
            f.write(out.encode())
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(solve_from_bytes(data))


if __name__ == "__main__":
    main()
