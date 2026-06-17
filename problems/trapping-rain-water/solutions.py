"""
Trapping Rain Water — LeetCode #42 (Hard)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches, progressing from brute force to optimal.
"""

from typing import List


# ==============================================================================
# Approach 1: Brute Force (Per-Index Scan)
# ==============================================================================
# Time:  O(n^2) — for each index, scan left and right to find max heights
# Space: O(1)   — only a constant number of variables used

class BruteForceSolution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        total_water = 0

        for i in range(n):
            # Find the tallest bar to the left of (and including) index i
            max_left = max(height[:i + 1])
            # Find the tallest bar to the right of (and including) index i
            max_right = max(height[i:])
            # Water at this position is bounded by the shorter of the two sides
            total_water += min(max_left, max_right) - height[i]

        return total_water


# ==============================================================================
# Approach 2: Prefix Max Arrays (Baseline)
# ==============================================================================
# Time:  O(n) — three linear passes (build max_left, build max_right, sum water)
# Space: O(n) — two auxiliary arrays of size n for prefix maxima

class PrefixMaxSolution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        if n == 0:
            return 0

        # Pass 1: compute max height from the left up to each index
        max_left = [0] * n
        max_left[0] = height[0]
        for i in range(1, n):
            max_left[i] = max(max_left[i - 1], height[i])

        # Pass 2: compute max height from the right up to each index
        max_right = [0] * n
        max_right[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            max_right[i] = max(max_right[i + 1], height[i])

        # Pass 3: calculate trapped water at each position using the formula
        # water[i] = min(max_left[i], max_right[i]) - height[i]
        total_water = 0
        for i in range(n):
            total_water += min(max_left[i], max_right[i]) - height[i]

        return total_water


# ==============================================================================
# Approach 3: Two Pointers (Optimal)
# ==============================================================================
# Time:  O(n) — each pointer moves at most n times; every element visited once
# Space: O(1) — only a fixed number of integer variables

class TwoPointerSolution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        max_left, max_right = 0, 0
        total_water = 0

        while left < right:
            if height[left] < height[right]:
                # The left side is the bottleneck — right side guaranteed >= left
                if height[left] >= max_left:
                    max_left = height[left]                 # update left boundary
                else:
                    total_water += max_left - height[left]  # accumulate trapped water
                left += 1
            else:
                # The right side is the bottleneck — left side guaranteed >= right
                if height[right] >= max_right:
                    max_right = height[right]                 # update right boundary
                else:
                    total_water += max_right - height[right]  # accumulate trapped water
                right -= 1

        return total_water


# ==============================================================================
# LeetCode submission (uses the optimal two-pointer approach)
# ==============================================================================

class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        max_left, max_right = 0, 0
        total_water = 0

        while left < right:
            if height[left] < height[right]:
                if height[left] >= max_left:
                    max_left = height[left]
                else:
                    total_water += max_left - height[left]
                left += 1
            else:
                if height[right] >= max_right:
                    max_right = height[right]
                else:
                    total_water += max_right - height[right]
                right -= 1

        return total_water
