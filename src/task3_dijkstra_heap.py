from __future__ import annotations
import heapq
from math import inf
from typing import Dict, Hashable, Tuple


Graph = Dict[Hashable, Dict[Hashable, float]]


def dijkstra_heap(graph: Graph, start: Hashable) -> Dict[Hashable, float]:
    """
    Dijkstra shortest paths from start to all vertices using a binary heap (heapq).
    Returns distances dict.
    """
    dist: Dict[Hashable, float] = {v: inf for v in graph}
    dist[start] = 0.0

    pq: list[Tuple[float, Hashable]] = [(0.0, start)]

    while pq:
        cur_dist, v = heapq.heappop(pq)

        # skip stale entries
        if cur_dist != dist[v]:
            continue

        for nb, w in graph[v].items():
            new_dist = cur_dist + w
            if new_dist < dist.get(nb, inf):
                dist[nb] = new_dist
                heapq.heappush(pq, (new_dist, nb))

    return dist


def main() -> None:
    print("=== Task 3: Dijkstra with Binary Heap ===")
    graph: Graph = {
        "A": {"B": 5, "C": 1},
        "B": {"A": 5, "C": 2, "D": 1},
        "C": {"A": 1, "B": 2, "D": 4, "E": 8},
        "D": {"B": 1, "C": 4, "E": 3},
        "E": {"C": 8, "D": 3},
    }

    start = "A"
    dist = dijkstra_heap(graph, start)
    for v in sorted(dist.keys()):
        print(f"{start} -> {v}: {dist[v]}")


if __name__ == "__main__":
    main()