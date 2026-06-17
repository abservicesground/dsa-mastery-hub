# ============================================================
# Problem: Target Sum (LeetCode #494)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from functools import lru_cache

# --- Approach 1: DP (Subset Sum Reduction) ---
# Time: O(n * S) | Space: O(S)
class SubsetSumSolution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        total = sum(nums)
        # P - N = target, P + N = total => P = (total + target) / 2
        if (total + target) % 2 != 0 or abs(target) > total:
            return 0

        subset_sum = (total + target) // 2
        dp = [0] * (subset_sum + 1)
        dp[0] = 1  # One way to make sum 0: choose nothing

        for num in nums:
            # Iterate backwards to avoid using same element twice
            for s in range(subset_sum, num - 1, -1):
                dp[s] += dp[s - num]

        return dp[subset_sum]


# --- Approach 2: Memoized DFS ---
# Time: O(n * S) | Space: O(n * S)
class MemoizedDFSSolution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        @lru_cache(maxsize=None)
        def dfs(index, current_sum):
            if index == len(nums):
                return 1 if current_sum == target else 0
            # Try adding or subtracting current number
            return (dfs(index + 1, current_sum + nums[index]) +
                    dfs(index + 1, current_sum - nums[index]))

        return dfs(0, 0)


# --- LeetCode Submission ---
class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        total = sum(nums)
        if (total + target) % 2 != 0 or abs(target) > total:
            return 0
        subset_sum = (total + target) // 2
        dp = [0] * (subset_sum + 1)
        dp[0] = 1
        for num in nums:
            for s in range(subset_sum, num - 1, -1):
                dp[s] += dp[s - num]
        return dp[subset_sum]
