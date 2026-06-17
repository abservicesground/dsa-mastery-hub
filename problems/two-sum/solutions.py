"""
Two Sum — LeetCode #1 (Easy)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches, progressing from brute force to optimal.
"""

from typing import List


# ==============================================================================
# Approach 1: Brute Force (Nested Loops)
# ==============================================================================
# Time:  O(n^2) — every pair is checked in the worst case
# Space: O(1)   — no additional data structures used

class BruteForceSolution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):  # start after i to avoid same-index reuse
                if nums[i] + nums[j] == target:
                    return [i, j]


# ==============================================================================
# Approach 2: Sorting + Two Pointers
# ==============================================================================
# Time:  O(n log n) — dominated by the sort; the two-pointer scan is O(n)
# Space: O(n)       — storing (value, original_index) pairs to preserve indices

class SortingTwoPointerSolution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Pair each value with its original index so we can recover positions
        # after sorting (sorting would otherwise destroy index information).
        indexed_nums = [(value, idx) for idx, value in enumerate(nums)]
        indexed_nums.sort(key=lambda pair: pair[0])

        left, right = 0, len(indexed_nums) - 1

        while left < right:
            current_sum = indexed_nums[left][0] + indexed_nums[right][0]

            if current_sum == target:
                return [indexed_nums[left][1], indexed_nums[right][1]]
            elif current_sum < target:
                left += 1   # sum too small — move left pointer to a larger value
            else:
                right -= 1  # sum too large — move right pointer to a smaller value


# ==============================================================================
# Approach 3: Hash Map — One-Pass (Optimal)
# ==============================================================================
# Time:  O(n) — single pass; each hash map lookup is O(1) average
# Space: O(n) — hash map stores up to n entries in the worst case

class HashMapSolution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}  # value -> index for previously visited elements

        for i, num in enumerate(nums):
            complement = target - num  # the value we need to pair with num

            if complement in seen:
                return [i, seen[complement]]  # complement was seen earlier

            # Record this element's index for future complement lookups
            seen[num] = i


# ==============================================================================
# LeetCode submission (uses the optimal hash map approach)
# ==============================================================================

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [i, seen[complement]]
            seen[num] = i
