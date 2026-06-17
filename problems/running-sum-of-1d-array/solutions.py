# ============================================================
# Problem: Running Sum of 1d Array (LeetCode #1480)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from itertools import accumulate

# --- Approach 1: In-Place Prefix Sum ---
# Time: O(n) | Space: O(1)
class InPlaceSolution:
    def runningSum(self, nums: list[int]) -> list[int]:
        for i in range(1, len(nums)):
            nums[i] += nums[i - 1]
        return nums


# --- Approach 2: itertools.accumulate ---
# Time: O(n) | Space: O(n)
class AccumulateSolution:
    def runningSum(self, nums: list[int]) -> list[int]:
        return list(accumulate(nums))


# --- LeetCode Submission ---
class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        for i in range(1, len(nums)):
            nums[i] += nums[i - 1]
        return nums
