# ============================================================
# Problem: Missing Number (LeetCode #268)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Gauss Sum ---
# Time: O(n) | Space: O(1)
class GaussSumSolution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        expected_sum = n * (n + 1) // 2  # Sum of 0..n
        actual_sum = sum(nums)
        return expected_sum - actual_sum


# --- Approach 2: XOR ---
# Time: O(n) | Space: O(1)
class XORSolution:
    def missingNumber(self, nums: list[int]) -> int:
        # XOR all indices 0..n with all values; duplicates cancel, leaving missing
        xor_result = len(nums)  # Start with n (the index we'd never loop to)
        for i, num in enumerate(nums):
            xor_result ^= i ^ num
        return xor_result


# --- Approach 3: Sorting ---
# Time: O(n log n) | Space: O(1)
class SortingSolution:
    def missingNumber(self, nums: list[int]) -> int:
        nums.sort()
        for i, num in enumerate(nums):
            if num != i:
                return i  # First index where value doesn't match
        return len(nums)  # Missing number is n itself


# --- LeetCode Submission ---
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        return len(nums) * (len(nums) + 1) // 2 - sum(nums)
