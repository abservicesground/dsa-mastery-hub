# ============================================================
# Problem: Search Insert Position (LeetCode #35)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from bisect import bisect_left

# --- Approach 1: Binary Search ---
# Time: O(log n) | Space: O(1)
class BinarySearchSolution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1  # target is in the right half
            else:
                right = mid - 1  # target is in the left half
        # left is the insertion point when target is not found
        return left


# --- Approach 2: Python bisect ---
# Time: O(log n) | Space: O(1)
class BisectSolution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        return bisect_left(nums, target)


# --- LeetCode Submission ---
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return left
