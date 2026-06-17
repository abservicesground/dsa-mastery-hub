# ============================================================
# Problem: Graph Valid Tree (LeetCode #261)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Union-Find ---
# Time: O(n * α(n)) | Space: O(n)
class UnionFindSolution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        # A tree has exactly n-1 edges
        if len(edges) != n - 1:
            return False

        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in edges:
            ru, rv = find(u), find(v)
            if ru == rv:
                return False  # Cycle detected
            parent[ru] = rv

        return True


# --- LeetCode Submission ---
class Solution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        parent = list(range(n))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for u, v in edges:
            ru, rv = find(u), find(v)
            if ru == rv:
                return False
            parent[ru] = rv
        return True
