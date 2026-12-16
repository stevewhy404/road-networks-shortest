# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun dot u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/stevewhy404/road-networks-shortest/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/stevewhy404/road-networks-shortest/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

A fast multi-source Dijkstra solver for the make.fun bounty: for each of
up to 32 directed road maps it finds the shortest distance from the
nearest dispatch hub to every node and reports the reachable-node count
and the sum of those distances, one line per map.

## How it works

- The whole test file is parsed in one pass.
- One Dijkstra run per map starts from all hubs at once, with heap
  entries packed into a single integer (distance and node together).
- Self-loops and roads into a hub are dropped while building the graph,
  and on dense maps parallel roads collapse to the shortest one.
- The count and sum accumulate as nodes settle, and the run stops as
  soon as every node has settled.
- Distances use Python's exact integers throughout, so sums past
  10^13 stay precise.

## Run it

The grader mounts one test at `/input/<id>.in` and reads the answer
from `/output/<id>.out`:

```sh
python3 -P -s main.py
```

Without a mounted input directory it reads standard input and writes
standard output, so the brief's sample works too:

```sh
printf '1\n5 6 2\n0 3\n0 1 4\n1 2 2\n3 2 1\n2 4 5\n0 4 10\n3 1 10\n' | python3 main.py
# 5 11
```
