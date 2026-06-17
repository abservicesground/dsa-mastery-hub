# ============================================================
# Problem: Remove Duplicates from Sorted Array II (LeetCode #80)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Two Pointers (Generalized) ---
# Time: O(n) | Space: O(1)
class TwoPointerSolution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 0
        for num in nums:
            # Allow if fewer than 2 placed, or different from 2 positions back
            if k < 2 or num != nums[k - 2]:
                nums[k] = num
                k += 1
        return k


# --- LeetCode Submission ---
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 0
        for num in nums:
            if k < 2 or num != nums[k - 2]:
                nums[k] = num
                k += 1
        return k
