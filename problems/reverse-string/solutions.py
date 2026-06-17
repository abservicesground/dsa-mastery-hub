# ============================================================
# Problem: Reverse String (LeetCode #344)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Two Pointers ---
# Time: O(n) | Space: O(1)
class TwoPointerSolution:
    def reverseString(self, s: list[str]) -> None:
        left, right = 0, len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1


# --- Approach 2: Python Slice ---
# Time: O(n) | Space: O(n)
class SliceSolution:
    def reverseString(self, s: list[str]) -> None:
        s[:] = s[::-1]


# --- LeetCode Submission ---
class Solution:
    def reverseString(self, s: list[str]) -> None:
        left, right = 0, len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
