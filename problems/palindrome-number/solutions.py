# ============================================================
# Problem: Palindrome Number (LeetCode #9)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Reverse Half ---
# Time: O(log n) | Space: O(1)
class ReverseHalfSolution:
    def isPalindrome(self, x: int) -> bool:
        # Negative or ends in 0 (but not 0 itself) can't be palindrome
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10
        # Even length: x == reversed_half
        # Odd length: x == reversed_half // 10 (discard middle digit)
        return x == reversed_half or x == reversed_half // 10


# --- Approach 2: String Comparison ---
# Time: O(log n) | Space: O(log n)
class StringSolution:
    def isPalindrome(self, x: int) -> bool:
        s = str(x)
        return s == s[::-1]


# --- LeetCode Submission ---
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10
        return x == reversed_half or x == reversed_half // 10
