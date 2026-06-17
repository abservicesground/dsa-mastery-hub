"""
Longest Increasing Subsequence — LeetCode #300 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: O(n^2) bottom-up DP (the baseline)
and O(n log n) patience sorting with binary search.
"""

import bisect


# ==============================================================================
# Approach 1: Bottom-Up Dynamic Programming
# ==============================================================================
# Time:  O(n^2) — for each element, scan all previous elements
# Space: O(n)   — dp array of length n

class BottomUpDPSolution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        # dp[i] = length of the longest increasing subsequence ending at index i
        dp = [1] * n  # every element is a subsequence of length 1

        for i in range(1, n):
            for j in range(i):
                # If nums[j] is smaller, we can extend the LIS ending at j
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)

        # The answer is the maximum LIS length ending at any index
        return max(dp)


# ==============================================================================
# Approach 2: Patience Sorting / Binary Search
# ==============================================================================
# Time:  O(n log n) — one binary search per element
# Space: O(n)       — tails array stores at most n elements

class PatienceSortingSolution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        # tails[k] = smallest tail element of any increasing subsequence of length k+1
        tails = []

        for num in nums:
            # Find the leftmost position where tails[pos] >= num
            pos = bisect.bisect_left(tails, num)

            if pos == len(tails):
                # num is larger than all tails — extends the longest subsequence
                tails.append(num)
            else:
                # Replace tails[pos] with num to keep the tail as small as possible
                tails[pos] = num

        # The length of tails equals the length of the LIS
        return len(tails)


# ==============================================================================
# LeetCode submission (uses the optimal patience sorting approach)
# ==============================================================================

class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        tails = []
        for num in nums:
            pos = bisect.bisect_left(tails, num)
            if pos == len(tails):
                tails.append(num)
            else:
                tails[pos] = num
        return len(tails)
