# ============================================================
# Problem: Jump Game II (LeetCode #45)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Greedy (BFS-style ranges) ---
# Time: O(n) | Space: O(1)
class GreedyBFSSolution:
    def jump(self, nums: list[int]) -> int:
        jumps = 0
        left = right = 0
        while right < len(nums) - 1:
            farthest = 0
            for i in range(left, right + 1):
                farthest = max(farthest, i + nums[i])
            left = right + 1
            right = farthest
            jumps += 1
        return jumps


# --- Approach 2: Greedy (Single Pass) ---
# Time: O(n) | Space: O(1)
class GreedySinglePassSolution:
    def jump(self, nums: list[int]) -> int:
        jumps = 0
        current_end = 0  # Farthest we can go without another jump
        farthest = 0     # Farthest we can go with one more jump
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == current_end:  # Must jump now
                jumps += 1
                current_end = farthest
        return jumps


# --- Approach 3: Dynamic Programming ---
# Time: O(n²) | Space: O(n)
class DPSolution:
    def jump(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [float('inf')] * n
        dp[0] = 0
        for i in range(n):
            for j in range(i + 1, min(n, i + nums[i] + 1)):
                dp[j] = min(dp[j], dp[i] + 1)
        return dp[-1]


# --- LeetCode Submission ---
class Solution:
    def jump(self, nums: list[int]) -> int:
        jumps = 0
        current_end = 0
        farthest = 0
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == current_end:
                jumps += 1
                current_end = farthest
        return jumps
