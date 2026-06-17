# ============================================================
# Problem: Find Closest Number to Zero (LeetCode #2239)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Linear Scan ---
# Time: O(n) | Space: O(1)
class LinearScanSolution:
    def findClosestNumber(self, nums: list[int]) -> int:
        closest = nums[0]
        for num in nums:
            if abs(num) < abs(closest) or (abs(num) == abs(closest) and num > closest):
                closest = num
        return closest


# --- Approach 2: min with Custom Key ---
# Time: O(n) | Space: O(1)
class MinKeySolution:
    def findClosestNumber(self, nums: list[int]) -> int:
        return min(nums, key=lambda x: (abs(x), -x))


# --- LeetCode Submission ---
class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        closest = nums[0]
        for num in nums:
            if abs(num) < abs(closest) or (abs(num) == abs(closest) and num > closest):
                closest = num
        return closest
