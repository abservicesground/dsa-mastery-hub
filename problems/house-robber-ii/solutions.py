"""
House Robber II — LeetCode #213 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: space-optimized two-pass DP and
full-array two-pass DP.

Key insight: houses in a circle means we cannot rob both house 0 and
house n-1. Split into two linear House Robber subproblems:
  - Rob houses 0 to n-2 (exclude last)
  - Rob houses 1 to n-1 (exclude first)
Take the maximum of the two results.
"""


# ==============================================================================
# Approach 1: DP Two Passes with Constant Space (Optimal)
# ==============================================================================
# Time:  O(n) — two linear passes, constant work per element
# Space: O(1) — only two variables maintained per pass

class ConstantSpaceSolution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]  # single house — just rob it

        def rob_linear(start: int, end: int) -> int:
            """Standard House Robber DP on nums[start..end] with O(1) space."""
            two_back = 0  # best loot from two positions ago
            one_back = 0  # best loot from one position ago
            for i in range(start, end + 1):
                # Either take this house (value + two_back) or skip it (one_back)
                current = max(nums[i] + two_back, one_back)
                two_back = one_back   # slide the window forward
                one_back = current
            return one_back

        # Break the circle: exclude last house OR exclude first house
        rob_excluding_last = rob_linear(0, len(nums) - 2)
        rob_excluding_first = rob_linear(1, len(nums) - 1)
        return max(rob_excluding_last, rob_excluding_first)


# ==============================================================================
# Approach 2: DP with Full Array
# ==============================================================================
# Time:  O(n) — two linear passes, constant work per element
# Space: O(n) — DP array stores one entry per house in each pass

class FullArrayDPSolution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])  # two houses — rob the richer one

        def rob_linear(start: int, end: int) -> int:
            """Standard House Robber DP on nums[start..end] with full DP array."""
            length = end - start + 1
            dp = [0] * length  # dp[i] = max loot from houses start..(start+i)
            dp[0] = nums[start]                         # only one house — rob it
            dp[1] = max(nums[start], nums[start + 1])   # two houses — pick the better one
            for i in range(2, length):
                # Take house (start + i) and add dp[i-2], or skip it and keep dp[i-1]
                dp[i] = max(nums[start + i] + dp[i - 2], dp[i - 1])
            return dp[-1]  # answer is the last entry

        # Break the circle: exclude last house OR exclude first house
        rob_excluding_last = rob_linear(0, len(nums) - 2)
        rob_excluding_first = rob_linear(1, len(nums) - 1)
        return max(rob_excluding_last, rob_excluding_first)


# ==============================================================================
# LeetCode submission (uses the optimal constant-space approach)
# ==============================================================================

class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def rob_linear(start: int, end: int) -> int:
            two_back = 0
            one_back = 0
            for i in range(start, end + 1):
                current = max(nums[i] + two_back, one_back)
                two_back = one_back
                one_back = current
            return one_back

        return max(rob_linear(0, len(nums) - 2),
                   rob_linear(1, len(nums) - 1))
