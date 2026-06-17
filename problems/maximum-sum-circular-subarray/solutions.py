# ============================================================
# Problem: Maximum Sum Circular Subarray (LeetCode #918)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        max_sum = cur_max = float('-inf')
        min_sum = cur_min = float('inf')
        total = 0
        for num in nums:
            cur_max = max(cur_max + num, num)
            max_sum = max(max_sum, cur_max)
            cur_min = min(cur_min + num, num)
            min_sum = min(min_sum, cur_min)
            total += num
        return max_sum if max_sum < 0 else max(max_sum, total - min_sum)
