# ============================================================
# Problem: Combinations (LeetCode #77)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Backtracking with Pruning ---
# Time: O(k * C(n,k)) | Space: O(k) recursion depth
class BacktrackSolution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        result = []

        def backtrack(start, combo):
            if len(combo) == k:
                result.append(combo[:])
                return
            # Prune: need (k - len(combo)) more, only (n - i + 1) available
            need = k - len(combo)
            for i in range(start, n - need + 2):
                combo.append(i)
                backtrack(i + 1, combo)
                combo.pop()

        backtrack(1, [])
        return result


# --- Approach 2: Iterative (Build Up) ---
# Time: O(k * C(n,k)) | Space: O(C(n,k))
class IterativeSolution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        combos = [[]]
        for _ in range(k):
            new_combos = []
            for combo in combos:
                start = combo[-1] + 1 if combo else 1
                for num in range(start, n + 1):
                    new_combos.append(combo + [num])
            combos = new_combos
        return combos


# --- LeetCode Submission ---
class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        result = []
        def backtrack(start, combo):
            if len(combo) == k:
                result.append(combo[:])
                return
            for i in range(start, n - (k - len(combo)) + 2):
                combo.append(i)
                backtrack(i + 1, combo)
                combo.pop()
        backtrack(1, [])
        return result
