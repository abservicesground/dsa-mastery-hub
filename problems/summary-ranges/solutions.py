# ============================================================
# Problem: Summary Ranges (LeetCode #228)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from itertools import groupby

# --- Approach 1: Two Pointers ---
# Time: O(n) | Space: O(1)
class TwoPointerSolution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        ranges = []
        i = 0
        while i < len(nums):
            start = nums[i]
            # extend the range while elements are consecutive
            while i + 1 < len(nums) and nums[i + 1] == nums[i] + 1:
                i += 1
            if start == nums[i]:
                ranges.append(str(start))
            else:
                ranges.append(f"{start}->{nums[i]}")
            i += 1
        return ranges


# --- Approach 2: Groupby with Enumerate Trick ---
# Time: O(n) | Space: O(n)
class GroupbySolution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        ranges = []
        # nums[i] - i is constant for consecutive elements
        for _, group in groupby(enumerate(nums), lambda p: p[1] - p[0]):
            elems = [val for _, val in group]
            if elems[0] == elems[-1]:
                ranges.append(str(elems[0]))
            else:
                ranges.append(f"{elems[0]}->{elems[-1]}")
        return ranges


# --- LeetCode Submission ---
class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        ranges = []
        i = 0
        while i < len(nums):
            start = nums[i]
            while i + 1 < len(nums) and nums[i + 1] == nums[i] + 1:
                i += 1
            if start == nums[i]:
                ranges.append(str(start))
            else:
                ranges.append(f"{start}->{nums[i]}")
            i += 1
        return ranges
