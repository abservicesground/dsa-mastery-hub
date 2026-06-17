"""
Binary Search — LeetCode #704 (Easy)

Original baseline solution credit: Gregory Hogg (@gahogg)
https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: a linear scan baseline and the optimal
binary search solution.
"""

from typing import List


# ==============================================================================
# Approach 1: Linear Scan (Baseline)
# ==============================================================================
# Time:  O(n) — every element may be checked in the worst case
# Space: O(1) — no additional data structures used

class LinearScanSolution:
    def search(self, nums: List[int], target: int) -> int:
        # Walk through every element, ignoring the sorted property
        for i in range(len(nums)):
            if nums[i] == target:  # found the target at index i
                return i
        return -1  # target not present in the array


# ==============================================================================
# Approach 2: Binary Search — Iterative (Optimal)
# ==============================================================================
# Time:  O(log n) — each comparison halves the search space
# Space: O(1)     — only three variables (left, right, mid)

class BinarySearchSolution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            # Compute midpoint without overflow (relevant in other languages)
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return mid           # target found at mid
            elif nums[mid] < target:
                left = mid + 1       # discard left half — target is larger
            else:
                right = mid - 1      # discard right half — target is smaller

        return -1  # search space exhausted, target not found


# ==============================================================================
# LeetCode submission (uses the optimal binary search approach)
# ==============================================================================

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
