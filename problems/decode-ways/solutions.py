"""
Decode Ways — LeetCode #91 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches, progressing from recursive memoization
to optimal constant-space dynamic programming.

Key insight: Fibonacci-like recurrence where each transition is gated by
validity checks (no leading zeros, two-digit codes must be 10-26).
"""


# ==============================================================================
# Approach 1: Recursive with Memoization (Top-Down)
# ==============================================================================
# Time:  O(n) — each position computed at most once
# Space: O(n) — memo dictionary + recursion stack

class MemoizationSolution:
    def numDecodings(self, s: str) -> int:
        memo = {}  # cache: position -> number of decodings from that position onward

        def decode(i):
            if i == len(s):
                return 1  # successfully decoded the entire string
            if s[i] == '0':
                return 0  # no letter maps to '0' — dead end
            if i in memo:
                return memo[i]  # already solved this subproblem

            # Option 1: take one digit (always valid since s[i] != '0')
            count = decode(i + 1)

            # Option 2: take two digits (valid only if the pair is 10-26)
            if i + 1 < len(s) and int(s[i:i + 2]) <= 26:
                count += decode(i + 2)

            memo[i] = count
            return count

        return decode(0)


# ==============================================================================
# Approach 2: Bottom-Up DP
# ==============================================================================
# Time:  O(n) — single pass through the string
# Space: O(n) — dp array of size n+1

class BottomUpDPSolution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        # dp[i] = number of ways to decode the first i characters (s[:i])
        dp = [0] * (n + 1)
        dp[0] = 1                              # empty prefix: one way (base case)
        dp[1] = 0 if s[0] == '0' else 1       # first char: valid only if non-zero

        for i in range(2, n + 1):
            # Single digit: s[i-1] can stand alone if it's not '0'
            if s[i - 1] != '0':
                dp[i] += dp[i - 1]

            # Two digits: s[i-2:i] is valid if it forms a number in [10, 26]
            two_digit = int(s[i - 2:i])
            if 10 <= two_digit <= 26:
                dp[i] += dp[i - 2]

        return dp[n]


# ==============================================================================
# Approach 3: Space-Optimized DP (Optimal)
# ==============================================================================
# Time:  O(n) — single pass through the string
# Space: O(1) — only two variables maintained

class SpaceOptimizedSolution:
    def numDecodings(self, s: str) -> int:
        # two_back corresponds to dp[i-2], one_back corresponds to dp[i-1]
        two_back = 1                            # dp[0]: empty prefix base case
        one_back = 0 if s[0] == '0' else 1     # dp[1]: first character

        for i in range(2, len(s) + 1):
            current = 0

            # Single-digit transition: valid if current char is not '0'
            if s[i - 1] != '0':
                current += one_back

            # Two-digit transition: valid if the pair is between 10 and 26
            two_digit = int(s[i - 2:i])
            if 10 <= two_digit <= 26:
                current += two_back

            two_back = one_back   # slide window forward
            one_back = current

        return one_back


# ==============================================================================
# LeetCode submission (uses the optimal space-optimized approach)
# ==============================================================================

class Solution:
    def numDecodings(self, s: str) -> int:
        two_back = 1
        one_back = 0 if s[0] == '0' else 1
        for i in range(2, len(s) + 1):
            current = 0
            if s[i - 1] != '0':
                current += one_back
            two_digit = int(s[i - 2:i])
            if 10 <= two_digit <= 26:
                current += two_back
            two_back = one_back
            one_back = current
        return one_back
