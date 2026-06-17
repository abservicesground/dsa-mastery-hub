"""
Koko Eating Bananas — LeetCode #875 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: Brute Force (linear search) and
Binary Search on the answer space.
"""

from typing import List
from math import ceil


# ==============================================================================
# Approach 1: Brute Force — Linear Search over Speeds
# ==============================================================================
# Time:  O(n * max(piles)) — try every speed from 1 to max(piles)
# Space: O(1)

class BruteForceSolution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Try every possible eating speed starting from 1
        for k in range(1, max(piles) + 1):
            # Calculate total hours needed at speed k
            total_hours = 0
            for pile in piles:
                total_hours += ceil(pile / k)  # each pile takes ceil(p/k) hours
            # Return the first speed that finishes in time
            if total_hours <= h:
                return k
        # Should never reach here since k = max(piles) always works in n hours
        return max(piles)


# ==============================================================================
# Approach 2: Binary Search on the Answer Space
# ==============================================================================
# Time:  O(n * log(max(piles))) — ~30 iterations of binary search, each O(n)
# Space: O(1)

class BinarySearchSolution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def can_finish(speed: int) -> bool:
            """Check if Koko can eat all bananas at this speed within h hours."""
            total_hours = 0
            for pile in piles:
                total_hours += ceil(pile / speed)
                # Early exit: already exceeded the time limit
                if total_hours > h:
                    return False
            return True

        # Search space: minimum speed is 1, maximum useful speed is max(piles)
        left, right = 1, max(piles)

        while left < right:
            mid = (left + right) // 2
            if can_finish(mid):
                right = mid       # this speed works — try to go slower
            else:
                left = mid + 1    # too slow — must eat faster

        return left  # left == right == minimum feasible speed


# ==============================================================================
# LeetCode submission (uses the Binary Search approach)
# ==============================================================================

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def k_works(k: int) -> bool:
            """Return True if eating speed k finishes all piles within h hours."""
            hours = 0
            for p in piles:
                hours += ceil(p / k)
            return hours <= h

        left = 1
        right = max(piles)  # maximum useful speed (eating faster has no benefit)

        while left < right:
            k = (left + right) // 2  # test the midpoint speed
            if k_works(k):
                right = k      # k works — search lower half for a slower speed
            else:
                left = k + 1   # k is too slow — search upper half

        return right
