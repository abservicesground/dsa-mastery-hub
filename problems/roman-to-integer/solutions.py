# ============================================================
# Problem: Roman to Integer (LeetCode #13)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Right to Left ---
# Time: O(n) | Space: O(1)
class RightToLeftSolution:
    def romanToInt(self, s: str) -> int:
        vals = {'I': 1, 'V': 5, 'X': 10, 'L': 50,
                'C': 100, 'D': 500, 'M': 1000}
        result = 0
        prev = 0
        for c in reversed(s):
            curr = vals[c]
            # If current < previous, it's a subtraction case (like IV, IX)
            result += curr if curr >= prev else -curr
            prev = curr
        return result


# --- Approach 2: Left to Right with Lookahead ---
# Time: O(n) | Space: O(1)
class LeftToRightSolution:
    def romanToInt(self, s: str) -> int:
        vals = {'I': 1, 'V': 5, 'X': 10, 'L': 50,
                'C': 100, 'D': 500, 'M': 1000}
        result = 0
        for i in range(len(s)):
            if i + 1 < len(s) and vals[s[i]] < vals[s[i + 1]]:
                result -= vals[s[i]]
            else:
                result += vals[s[i]]
        return result


# --- LeetCode Submission ---
class Solution:
    def romanToInt(self, s: str) -> int:
        vals = {'I': 1, 'V': 5, 'X': 10, 'L': 50,
                'C': 100, 'D': 500, 'M': 1000}
        result = 0
        prev = 0
        for c in reversed(s):
            curr = vals[c]
            result += curr if curr >= prev else -curr
            prev = curr
        return result
