"""
Maximum Product Subarray — LeetCode #152 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches, progressing from brute force to an
optimal single-pass dynamic programming solution that tracks both the
running minimum and maximum product.

Key insight: negatives can flip signs, so we must track both current_max
and current_min at every position.
"""


# ==============================================================================
# Approach 1: Brute Force
# ==============================================================================
# Time:  O(n^2) — enumerate every subarray via two nested loops
# Space: O(1)   — only a few scalar variables

class BruteForceSolution:
    def maxProduct(self, nums: list[int]) -> int:
        max_product = nums[0]  # at least one element is guaranteed

        for i in range(len(nums)):
            current_product = 1
            for j in range(i, len(nums)):
                current_product *= nums[j]           # extend subarray by one element
                max_product = max(max_product, current_product)  # update global best

        return max_product


# ==============================================================================
# Approach 2: Track Min/Max DP (Optimal)
# ==============================================================================
# Time:  O(n) — single pass through the array
# Space: O(1) — three scalar variables maintained

class TrackMinMaxSolution:
    def maxProduct(self, nums: list[int]) -> int:
        # current_max: largest product of any subarray ending at the current index
        # current_min: smallest (most negative) product ending at the current index
        # global_max:  overall answer across all positions
        current_max = current_min = global_max = nums[0]

        for i in range(1, len(nums)):
            # Three candidates for the product ending at index i:
            #   1. nums[i] alone        — start a fresh subarray
            #   2. current_max * nums[i] — extend the best positive run
            #   3. current_min * nums[i] — negative * negative = positive
            candidates = (nums[i], current_max * nums[i], current_min * nums[i])
            current_max = max(candidates)  # best product ending here
            current_min = min(candidates)  # worst product ending here (may flip later)
            global_max = max(global_max, current_max)

        return global_max


# ==============================================================================
# LeetCode submission (uses the optimal Track Min/Max approach)
# ==============================================================================

class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        current_max = current_min = global_max = nums[0]
        for i in range(1, len(nums)):
            candidates = (nums[i], current_max * nums[i], current_min * nums[i])
            current_max = max(candidates)
            current_min = min(candidates)
            global_max = max(global_max, current_max)
        return global_max
