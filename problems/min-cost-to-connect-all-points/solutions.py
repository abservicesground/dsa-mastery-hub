# ============================================================
# Problem: Min Cost to Connect All Points (LeetCode #1584)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

import heapq

# --- Approach 1: Prim's Algorithm ---
# Time: O(n² log n) | Space: O(n²)
class PrimSolution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        visited = set()
        heap = [(0, 0)]  # (cost, point_index)
        total_cost = 0

        while len(visited) < n:
            cost, i = heapq.heappop(heap)
            if i in visited:
                continue
            visited.add(i)
            total_cost += cost

            for j in range(n):
                if j not in visited:
                    dist = (abs(points[i][0] - points[j][0]) +
                            abs(points[i][1] - points[j][1]))
                    heapq.heappush(heap, (dist, j))

        return total_cost


# --- Approach 2: Kruskal's Algorithm ---
# Time: O(n² log n) | Space: O(n²)
class KruskalSolution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        # Generate all edges
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                dist = (abs(points[i][0] - points[j][0]) +
                        abs(points[i][1] - points[j][1]))
                edges.append((dist, i, j))
        edges.sort()

        # Union-Find
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        total = 0
        edges_added = 0
        for cost, u, v in edges:
            root_u, root_v = find(u), find(v)
            if root_u != root_v:
                parent[root_u] = root_v
                total += cost
                edges_added += 1
                if edges_added == n - 1:
                    break

        return total


# --- LeetCode Submission ---
class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        visited = set()
        heap = [(0, 0)]
        total_cost = 0
        while len(visited) < n:
            cost, i = heapq.heappop(heap)
            if i in visited:
                continue
            visited.add(i)
            total_cost += cost
            for j in range(n):
                if j not in visited:
                    dist = (abs(points[i][0] - points[j][0]) +
                            abs(points[i][1] - points[j][1]))
                    heapq.heappush(heap, (dist, j))
        return total_cost
