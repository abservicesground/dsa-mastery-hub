"""
Longest Common Subsequence — LeetCode #1143 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: top-down memoization and bottom-up
tabulation, both running in O(m * n) time.
"""

from functools import lru_cache


# ==============================================================================
# Approach 1: Top-Down Memoization
# ==============================================================================
# Time:  O(m * n) — at most m * n unique (i, j) states, each computed in O(1)
# Space: O(m * n) — memoization cache + recursion stack up to O(m + n)

class TopDownMemoizationSolution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        @lru_cache(maxsize=None)
        def dp(i, j):
            # Base case: one string is fully consumed
            if i == len(text1) or j == len(text2):
                return 0

            # Characters match — include in LCS and advance both pointers
            if text1[i] == text2[j]:
                return 1 + dp(i + 1, j + 1)

            # Characters differ — try skipping one character from each string
            return max(dp(i + 1, j),  # skip char in text1
                       dp(i, j + 1))  # skip char in text2

        return dp(0, 0)


# ==============================================================================
# Approach 2: Bottom-Up Tabulation
# ==============================================================================
# Time:  O(m * n) — two nested loops over the lengths of both strings
# Space: O(m * n) — 2D dp table of size (m + 1) x (n + 1)

class BottomUpTabulationSolution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)

        # dp[i][j] = LCS length of text1[:i] and text2[:j]
        # Row 0 and column 0 are base cases (empty string) = 0
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    # Characters match — extend LCS from diagonal
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    # No match — carry forward the best from skipping either char
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

        return dp[m][n]


# ==============================================================================
# LeetCode submission (uses the optimal bottom-up tabulation approach)
# ==============================================================================

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        return dp[m][n]
