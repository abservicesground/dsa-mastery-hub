"""
Largest Rectangle in Histogram — LeetCode #84 (Hard)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: brute force and monotonic increasing stack.
"""


# ==============================================================================
# Approach 1: Brute Force
# ==============================================================================
# Time:  O(n^2) — for each bar, expand rightward tracking the minimum height
# Space: O(1)   — only a few tracking variables

class BruteForceSolution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        n = len(heights)
        max_area = 0

        for i in range(n):
            min_height = heights[i]  # minimum height in the window [i..j]

            for j in range(i, n):
                min_height = min(min_height, heights[j])  # extend window rightward
                area = min_height * (j - i + 1)  # width = j - i + 1
                max_area = max(max_area, area)

        return max_area


# ==============================================================================
# Approach 2: Monotonic Increasing Stack
# ==============================================================================
# Time:  O(n) — each bar is pushed and popped at most once (2n total operations)
# Space: O(n) — stack can hold up to n entries for strictly increasing input

class MonotonicStackSolution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        max_area = 0
        stack = []  # stores (start_index, height) in increasing height order
        n = len(heights)

        for i, h in enumerate(heights):
            start = i  # leftmost index where this bar's height can extend

            # Pop all taller bars — they cannot extend past the current bar
            while stack and stack[-1][1] > h:
                popped_start, popped_height = stack.pop()
                area = popped_height * (i - popped_start)  # width = current - popped start
                max_area = max(max_area, area)
                start = popped_start  # current bar inherits the popped bar's left boundary

            # Push current bar with its extended start position
            stack.append((start, h))

        # Flush remaining bars — they all extend to the end of the histogram
        for start, height in stack:
            area = height * (n - start)  # width = total length - start position
            max_area = max(max_area, area)

        return max_area


# ==============================================================================
# LeetCode submission (uses the monotonic increasing stack approach)
# ==============================================================================

class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        max_area = 0
        stack = []
        n = len(heights)
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                popped_start, popped_height = stack.pop()
                area = popped_height * (i - popped_start)
                max_area = max(max_area, area)
                start = popped_start
            stack.append((start, h))
        for start, height in stack:
            area = height * (n - start)
            max_area = max(max_area, area)
        return max_area
