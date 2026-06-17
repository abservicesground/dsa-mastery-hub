# Problem: 11. Container With Most Water
# Link: https://leetcode.com/problems/container-with-most-water/
# Original baseline credit: Gregory Hogg (@gahogg)

from typing import List


# ============================================================================
# Approach 1: Brute Force — O(n^2) time, O(1) space
# ============================================================================

class BruteForce:
    """Check every pair of lines and return the maximum area."""

    def maxArea(self, height: List[int]) -> int:
        n = len(height)
        max_area = 0

        for i in range(n):                          # left line
            for j in range(i + 1, n):               # right line
                width = j - i
                h = min(height[i], height[j])       # water level = shorter line
                area = width * h
                max_area = max(max_area, area)

        return max_area


# ============================================================================
# Approach 2: Two Pointers — O(n) time, O(1) space
# ============================================================================

class TwoPointers:
    """
    Start from the widest container and shrink inward, always moving the
    pointer at the shorter line because that is the only move that can
    potentially increase the area.
    """

    def maxArea(self, height: List[int]) -> int:
        n = len(height)
        l, r = 0, n - 1                            # widest possible container
        max_area = 0

        while l < r:
            width = r - l
            h = min(height[l], height[r])           # height limited by shorter line
            area = width * h
            max_area = max(max_area, area)

            # Move the pointer on the shorter side inward.
            # Moving the taller side can never help: width shrinks and the
            # limiting height stays the same or drops.
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1

        return max_area
