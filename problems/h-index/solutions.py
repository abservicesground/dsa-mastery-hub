# ============================================================
# Problem: H-Index (LeetCode #274)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Counting Sort ---
# Time: O(n) | Space: O(n)
class CountingSortSolution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)
        count = [0] * (n + 1)
        for c in citations:
            count[min(c, n)] += 1  # Cap at n since h ≤ n

        total = 0
        for h in range(n, -1, -1):
            total += count[h]
            if total >= h:  # At least h papers have ≥ h citations
                return h
        return 0


# --- Approach 2: Sort and Scan ---
# Time: O(n log n) | Space: O(1)
class SortSolution:
    def hIndex(self, citations: list[int]) -> int:
        citations.sort(reverse=True)
        h = 0
        for i, c in enumerate(citations):
            if c >= i + 1:
                h = i + 1
            else:
                break
        return h


# --- LeetCode Submission ---
class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)
        count = [0] * (n + 1)
        for c in citations:
            count[min(c, n)] += 1
        total = 0
        for h in range(n, -1, -1):
            total += count[h]
            if total >= h:
                return h
        return 0
