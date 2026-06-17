# ============================================================
# Problem: Bitwise AND of Numbers Range (LeetCode #201)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Common Prefix (Shift) ---
# Time: O(log n) | Space: O(1)
class CommonPrefixSolution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        shift = 0
        while left != right:
            left >>= 1
            right >>= 1
            shift += 1
        return left << shift


# --- Approach 2: Brian Kernighan's Trick ---
# Time: O(log n) | Space: O(1)
class KernighanSolution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        while right > left:
            right &= right - 1  # Clear rightmost set bit
        return right


# --- LeetCode Submission ---
class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        shift = 0
        while left != right:
            left >>= 1
            right >>= 1
            shift += 1
        return left << shift
