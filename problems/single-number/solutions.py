# ============================================================
# Problem: Single Number (LeetCode #136)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: XOR ---
# Time: O(n) | Space: O(1)
class XORSolution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0
        for num in nums:
            result ^= num  # Pairs cancel: a ^ a = 0
        return result


# --- LeetCode Submission ---
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0
        for num in nums:
            result ^= num
        return result
