# ============================================================
# Problem: Remove Element (LeetCode #27)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Two Pointers (Overwrite) ---
# Time: O(n) | Space: O(1)
class OverwriteSolution:
    def removeElement(self, nums: list[int], val: int) -> int:
        write = 0  # Write position
        for num in nums:
            if num != val:
                nums[write] = num
                write += 1
        return write


# --- Approach 2: Two Pointers (Swap with End) ---
# Time: O(n) | Space: O(1)
class SwapSolution:
    def removeElement(self, nums: list[int], val: int) -> int:
        i = 0
        n = len(nums)
        while i < n:
            if nums[i] == val:
                nums[i] = nums[n - 1]  # Swap with last
                n -= 1  # Shrink array
            else:
                i += 1
        return n


# --- LeetCode Submission ---
class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        write = 0
        for num in nums:
            if num != val:
                nums[write] = num
                write += 1
        return write
