"""
Climbing Stairs — LeetCode #70 (Easy)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains four approaches, progressing from naive recursion to
optimal constant-space dynamic programming.
"""


# ==============================================================================
# Approach 1: Naive Recursion
# ==============================================================================
# Time:  O(2^n) — the recursion tree branches twice at each level
# Space: O(n)   — maximum recursion depth is n

class NaiveRecursiveSolution:
    def climbStairs(self, n: int) -> int:
        # Base cases: one way to climb 1 step, two ways to climb 2 steps
        if n == 1:
            return 1
        if n == 2:
            return 2
        # To reach step n, we came from step n-1 (1 step) or n-2 (2 steps)
        return self.climbStairs(n - 1) + self.climbStairs(n - 2)


# ==============================================================================
# Approach 2: Top-Down Memoization
# ==============================================================================
# Time:  O(n) — each subproblem computed once, then looked up in O(1)
# Space: O(n) — memo dictionary + recursion stack, both up to n entries deep

class MemoizationSolution:
    def climbStairs(self, n: int) -> int:
        memo = {}  # cache: step number -> number of distinct ways

        def dp(i):
            if i == 1:
                return 1
            if i == 2:
                return 2
            if i in memo:
                return memo[i]  # already computed — skip redundant work
            memo[i] = dp(i - 1) + dp(i - 2)
            return memo[i]

        return dp(n)


# ==============================================================================
# Approach 3: Bottom-Up Tabulation
# ==============================================================================
# Time:  O(n) — single pass from 3 to n
# Space: O(n) — dp array of size n+1

class TabulationSolution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n  # 1 way for n=1, 2 ways for n=2
        dp = [0] * (n + 1)
        dp[1] = 1  # one way to reach step 1
        dp[2] = 2  # two ways to reach step 2
        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]  # combine the two preceding states
        return dp[n]


# ==============================================================================
# Approach 4: Bottom-Up with Constant Space (Optimal)
# ==============================================================================
# Time:  O(n) — single pass, constant work per step
# Space: O(1) — only two variables maintained regardless of n

class ConstantSpaceSolution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        if n == 2:
            return 2
        # Sliding window: only the two most recent values matter
        two_back = 1   # ways to reach step 1
        one_back = 2   # ways to reach step 2
        for i in range(2, n):
            next_num = two_back + one_back  # ways to reach the current step
            two_back = one_back             # slide window forward
            one_back = next_num
        return one_back


# ==============================================================================
# LeetCode submission (uses the optimal constant-space approach)
# ==============================================================================

class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        if n == 2:
            return 2
        two_back = 1
        one_back = 2
        for i in range(2, n):
            next_num = two_back + one_back
            two_back = one_back
            one_back = next_num
        return one_back
