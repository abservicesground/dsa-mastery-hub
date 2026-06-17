# ============================================================
# Problem: Network Delay Time (LeetCode #743)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

import heapq
from collections import defaultdict

# --- Approach 1: Dijkstra's Algorithm (Min-Heap) ---
# Time: O(E log V) | Space: O(V + E)
class DijkstraSolution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        # Build adjacency list
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))

        dist = {}  # node -> shortest distance from k
        heap = [(0, k)]  # (distance, node)

        while heap:
            d, node = heapq.heappop(heap)
            if node in dist:
                continue  # Already found shorter path
            dist[node] = d

            for neighbor, weight in graph[node]:
                if neighbor not in dist:
                    heapq.heappush(heap, (d + weight, neighbor))

        # All nodes must be reachable; answer is the max distance
        return max(dist.values()) if len(dist) == n else -1


# --- Approach 2: Bellman-Ford ---
# Time: O(V * E) | Space: O(V)
class BellmanFordSolution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        dist = [float('inf')] * (n + 1)
        dist[k] = 0

        # Relax all edges n-1 times
        for _ in range(n - 1):
            for u, v, w in times:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w

        max_dist = max(dist[1:])  # Skip index 0 (1-indexed)
        return max_dist if max_dist < float('inf') else -1


# --- LeetCode Submission ---
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))
        dist = {}
        heap = [(0, k)]
        while heap:
            d, node = heapq.heappop(heap)
            if node in dist:
                continue
            dist[node] = d
            for neighbor, weight in graph[node]:
                if neighbor not in dist:
                    heapq.heappush(heap, (d + weight, neighbor))
        return max(dist.values()) if len(dist) == n else -1
