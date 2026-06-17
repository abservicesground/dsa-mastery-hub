# ============================================================
# Problem: Max Number of K-Sum Pairs (LeetCode #1679)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import Counter

# --- Approach 1: Hash Map (Counter) ---
# Time: O(n) | Space: O(n)
class CounterSolution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        count = Counter(nums)
        ops = 0
        for num in count:
            complement = k - num
            if complement in count:
                if num == complement:
                    ops += count[num] // 2
                elif num < complement:
                    ops += min(count[num], count[complement])
        return ops


# --- Approach 2: Sort + Two Pointers ---
# Time: O(n log n) | Space: O(1)
class TwoPointerSolution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        nums.sort()
        left, right = 0, len(nums) - 1
        ops = 0
        while left < right:
            total = nums[left] + nums[right]
            if total == k:
                ops += 1
                left += 1
                right -= 1
            elif total < k:
                left += 1
            else:
                right -= 1
        return ops


# --- LeetCode Submission ---
class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        count = Counter(nums)
        ops = 0
        for num in count:
            complement = k - num
            if complement in count:
                if num == complement:
                    ops += count[num] // 2
                elif num < complement:
                    ops += min(count[num], count[complement])
        return ops
