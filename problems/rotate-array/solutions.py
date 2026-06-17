# ============================================================
# Problem: Rotate Array (LeetCode #189)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class ReverseSolution:
    def rotate(self, nums: list[int], k: int) -> None:
        k %= len(nums)
        nums.reverse()
        nums[:k] = nums[:k][::-1]
        nums[k:] = nums[k:][::-1]

class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k %= len(nums)
        nums.reverse()
        nums[:k] = nums[:k][::-1]
        nums[k:] = nums[k:][::-1]
