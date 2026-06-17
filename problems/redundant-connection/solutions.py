# ============================================================
# Problem: Redundant Connection (LeetCode #684)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import defaultdict

# --- Approach 1: Union-Find ---
# Time: O(n * α(n)) ≈ O(n) | Space: O(n)
class UnionFindSolution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        parent = list(range(len(edges) + 1))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # Path compression
                x = parent[x]
            return x

        for u, v in edges:
            root_u, root_v = find(u), find(v)
            if root_u == root_v:
                return [u, v]  # Already connected — this edge is redundant
            parent[root_u] = root_v

        return []


# --- Approach 2: DFS Cycle Detection ---
# Time: O(n²) | Space: O(n)
class DFSSolution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        graph = defaultdict(set)

        def dfs(source, target, visited):
            if source == target:
                return True
            visited.add(source)
            for neighbor in graph[source]:
                if neighbor not in visited and dfs(neighbor, target, visited):
                    return True
            return False

        for u, v in edges:
            if u in graph and v in graph and dfs(u, v, set()):
                return [u, v]
            graph[u].add(v)
            graph[v].add(u)

        return []


# --- LeetCode Submission ---
class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        parent = list(range(len(edges) + 1))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for u, v in edges:
            ru, rv = find(u), find(v)
            if ru == rv:
                return [u, v]
            parent[ru] = rv
        return []
