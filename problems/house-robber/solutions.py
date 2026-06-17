"""
House Robber — LeetCode #198 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches, progressing from naive recursion to
optimal constant-space dynamic programming.

Core recurrence: dp[i] = max(nums[i] + dp[i-2], dp[i-1])
At each house, either take it (add value, skip neighbor) or skip it.
"""


# ==============================================================================
# Approach 1: Naive Recursion
# ==============================================================================
# Time:  O(2^n) — each call branches into two subproblems
# Space: O(n)   — maximum recursion depth is n

class NaiveRecursiveSolution:
    def rob(self, nums: list[int]) -> int:
        def helper(i):
            if i < 0:
                return 0  # no houses left to consider
            if i == 0:
                return nums[0]  # only one house — rob it
            # Take house i (skip i-1) or skip house i
            return max(nums[i] + helper(i - 2), helper(i - 1))

        return helper(len(nums) - 1)


# ==============================================================================
# Approach 2: Top-Down Memoization
# ==============================================================================
# Time:  O(n) — each subproblem computed once, then looked up in O(1)
# Space: O(n) — memo dictionary + recursion stack, both up to n entries deep

class MemoizationSolution:
    def rob(self, nums: list[int]) -> int:
        memo = {}  # cache: index -> max loot from houses 0..index

        def helper(i):
            if i < 0:
                return 0
            if i == 0:
                return nums[0]
            if i in memo:
                return memo[i]  # already computed — skip redundant work
            # Decide: take house i or skip it
            memo[i] = max(nums[i] + helper(i - 2), helper(i - 1))
            return memo[i]

        return helper(len(nums) - 1)


# ==============================================================================
# Approach 3: Bottom-Up with Constant Space (Optimal)
# ==============================================================================
# Time:  O(n) — single pass, constant work per house
# Space: O(1) — only two variables maintained regardless of input size

class ConstantSpaceSolution:
    def rob(self, nums: list[int]) -> int:
        # two_back = best loot excluding the previous house
        # one_back = best loot including up to the previous house
        two_back = 0
        one_back = nums[0]
        for i in range(1, len(nums)):
            # Take this house (value + two_back) or skip it (one_back)
            current = max(nums[i] + two_back, one_back)
            two_back = one_back   # slide window forward
            one_back = current
        return one_back


# ==============================================================================
# LeetCode submission (uses the optimal constant-space approach)
# ==============================================================================

class Solution:
    def rob(self, nums: list[int]) -> int:
        two_back = 0
        one_back = nums[0]
        for i in range(1, len(nums)):
            current = max(nums[i] + two_back, one_back)
            two_back = one_back
            one_back = current
        return one_back
