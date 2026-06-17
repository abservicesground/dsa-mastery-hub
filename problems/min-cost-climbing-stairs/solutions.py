# ============================================================
# Problem: Min Cost Climbing Stairs (LeetCode #746)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from functools import lru_cache

# --- Approach 1: Bottom-Up DP (O(1) Space) ---
# Time: O(n) | Space: O(1)
class OptimalSolution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        prev2, prev1 = cost[0], cost[1]
        for i in range(2, len(cost)):
            current = cost[i] + min(prev1, prev2)
            prev2, prev1 = prev1, current
        return min(prev1, prev2)  # Can arrive at top from either of last two steps


# --- Approach 2: Bottom-Up DP (Array) ---
# Time: O(n) | Space: O(n)
class DPArraySolution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        # dp[i] = minimum cost to reach step i
        dp = [0] * (n + 1)
        for i in range(2, n + 1):
            dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])
        return dp[n]


# --- Approach 3: Top-Down DP (Memoization) ---
# Time: O(n) | Space: O(n)
class MemoSolution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)

        @lru_cache(maxsize=None)
        def dp(i):
            if i <= 1:
                return 0  # Can start at step 0 or 1 for free
            return min(dp(i - 1) + cost[i - 1], dp(i - 2) + cost[i - 2])

        return dp(n)


# --- LeetCode Submission ---
class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        prev2, prev1 = cost[0], cost[1]
        for i in range(2, len(cost)):
            current = cost[i] + min(prev1, prev2)
            prev2, prev1 = prev1, current
        return min(prev1, prev2)
