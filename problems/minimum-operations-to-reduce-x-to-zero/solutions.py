# ============================================================
# Problem: Minimum Operations to Reduce X to Zero (LeetCode #1658)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        target = sum(nums) - x
        if target < 0: return -1
        if target == 0: return len(nums)
        max_len = -1
        curr_sum = left = 0
        for right in range(len(nums)):
            curr_sum += nums[right]
            while curr_sum > target:
                curr_sum -= nums[left]
                left += 1
            if curr_sum == target:
                max_len = max(max_len, right - left + 1)
        return len(nums) - max_len if max_len != -1 else -1
