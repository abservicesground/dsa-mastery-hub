"""
Unique Paths — LeetCode #62 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches, progressing from 2D dynamic programming
to an O(1)-space combinatorics solution.
"""

from math import comb


# ==============================================================================
# Approach 1: 2D Dynamic Programming
# ==============================================================================
# Time:  O(m * n) — fill every cell of the m x n grid once
# Space: O(m * n) — store the full 2D table

class TwoDimensionalDPSolution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Build an m x n table where dp[i][j] = number of paths to cell (i, j)
        dp = [[0] * n for _ in range(m)]

        # Base case: first column — only one way to reach any cell (all downs)
        for i in range(m):
            dp[i][0] = 1

        # Base case: first row — only one way to reach any cell (all rights)
        for j in range(n):
            dp[0][j] = 1

        # Fill the rest: each cell is the sum of the cell above and to the left
        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

        return dp[m - 1][n - 1]


# ==============================================================================
# Approach 2: 1D Dynamic Programming (Space-Optimized)
# ==============================================================================
# Time:  O(m * n) — same nested iteration as the 2D approach
# Space: O(n)     — only a single row is stored

class OneDimensionalDPSolution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Start with the first row: every cell has exactly 1 path
        dp = [1] * n

        # Process each subsequent row
        for i in range(1, m):
            for j in range(1, n):
                # dp[j] currently holds the value from the row above
                # dp[j-1] already holds the updated value for this row
                dp[j] += dp[j - 1]

        return dp[n - 1]


# ==============================================================================
# Approach 3: Math (Combinatorics)
# ==============================================================================
# Time:  O(m + n) — computing the binomial coefficient
# Space: O(1)     — only a constant number of variables

class CombinatoricsSolution:
    def uniquePaths(self, m: int, n: int) -> int:
        # The robot makes (m-1) down-moves and (n-1) right-moves
        # Total moves = m + n - 2, choose which (m-1) of them are down-moves
        return comb(m + n - 2, m - 1)


# ==============================================================================
# LeetCode submission (uses the combinatorics approach for optimal performance)
# ==============================================================================

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        return comb(m + n - 2, m - 1)
