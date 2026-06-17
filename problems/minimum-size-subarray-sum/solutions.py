# ============================================================
# Problem: Minimum Size Subarray Sum (LeetCode #209)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

import bisect

# --- Approach 1: Sliding Window ---
# Time: O(n) | Space: O(1)
class SlidingWindowSolution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        current_sum = 0
        min_len = float('inf')
        for right in range(len(nums)):
            current_sum += nums[right]
            # Shrink window while sum meets target
            while current_sum >= target:
                min_len = min(min_len, right - left + 1)
                current_sum -= nums[left]
                left += 1
        return min_len if min_len != float('inf') else 0


# --- Approach 2: Prefix Sum + Binary Search ---
# Time: O(n log n) | Space: O(n)
class PrefixSumSolution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        min_len = float('inf')
        for i in range(n):
            needed = prefix[i] + target
            # Find smallest j > i such that prefix[j] >= needed
            j = bisect.bisect_left(prefix, needed, i + 1)
            if j <= n:
                min_len = min(min_len, j - i)

        return min_len if min_len != float('inf') else 0


# --- LeetCode Submission ---
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        current_sum = 0
        min_len = float('inf')
        for right in range(len(nums)):
            current_sum += nums[right]
            while current_sum >= target:
                min_len = min(min_len, right - left + 1)
                current_sum -= nums[left]
                left += 1
        return min_len if min_len != float('inf') else 0
