"""Shortest paths from dispatch hubs across many directed road maps.

Each test file holds T maps.  For every map we run one multi-source
Dijkstra from all of its hubs at once and report how many nodes are
reachable together with the sum of their shortest distances.

Speed notes (the score is CPU time):
  * the whole input is parsed in one C-level split/map pass;
  * heap entries are packed into a single int (distance << 13 | node,
    node ids stay below 8192), so heap comparisons touch one int;
  * self-loops and roads into a hub (distance already 0) are dropped
    while the adjacency lists are built, they can never improve a
    distance;
  * on dense maps, where many parallel roads join the same pair, only
    the shortest road of each pair is kept;
  * the reachable count and distance sum are accumulated as nodes
    settle, so there is no final scan over all distances.
"""

import os
from _heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    """Return the answer lines for one test file's bytes."""
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    out_lines = []
    append_line = out_lines.append
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        seg = nums[pos:pos + 3 * m]
        pos += 3 * m

        dist = [INF] * n
        for h in hubs:
            dist[h] = 0

        adj = [[] for _ in range(n)]
        if m > 16 * n and n <= 700:
            # Dense map: collapse parallel roads to the shortest one.
            best = {}
            best_get = best.get
            for u, v, w in zip(seg[0::3], seg[1::3], seg[2::3]):
                if u != v and dist[v]:
                    key = (u << 13) | v
                    old = best_get(key)
                    if old is None or w < old:
                        best[key] = w
            for key, w in best.items():
                adj[key >> 13].append((key & 8191, w))
        else:
            for u, v, w in zip(seg[0::3], seg[1::3], seg[2::3]):
                if u != v and dist[v]:
                    adj[u].append((v, w))

        # Packed entries: a hub's distance is 0, so its entry is the node.
        heap = []
        push = heappush
        pop = heappop
        for h in hubs:
            push(heap, h)
        settled = 0
        total = 0
        while heap:
            entry = pop(heap)
            u = entry & 8191
            d = entry >> 13
            if d != dist[u]:
                continue  # outdated entry, a shorter one already settled
            settled += 1
            total += d
            if settled == n:
                break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        append_line(f"{settled} {total}")
    return "\n".join(out_lines) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    try:
        names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, name[:-3] + ".out")
        with open(out_path, "wb") as fh:
            fh.write(solve(data).encode())
    else:
        # No mounted input (the brief's sample check): stdin -> stdout.
        import sys

        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
