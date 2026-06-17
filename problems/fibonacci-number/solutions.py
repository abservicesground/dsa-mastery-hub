# ============================================================
# Problem: Fibonacci Number (LeetCode #509)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from functools import lru_cache

# --- Approach 1: Iterative (Space Optimized) ---
# Time: O(n) | Space: O(1)
class IterativeSolution:
    def fib(self, n: int) -> int:
        if n <= 1:
            return n
        prev2, prev1 = 0, 1
        for _ in range(2, n + 1):
            prev2, prev1 = prev1, prev2 + prev1
        return prev1


# --- Approach 2: Top-Down DP (Memoization) ---
# Time: O(n) | Space: O(n)
class MemoSolution:
    def fib(self, n: int) -> int:
        @lru_cache(maxsize=None)
        def dp(i):
            if i <= 1:
                return i
            return dp(i - 1) + dp(i - 2)
        return dp(n)


# --- Approach 3: Matrix Exponentiation ---
# Time: O(log n) | Space: O(1)
class MatrixSolution:
    def fib(self, n: int) -> int:
        if n <= 1:
            return n

        def multiply(A, B):
            return [
                [A[0][0]*B[0][0] + A[0][1]*B[1][0],
                 A[0][0]*B[0][1] + A[0][1]*B[1][1]],
                [A[1][0]*B[0][0] + A[1][1]*B[1][0],
                 A[1][0]*B[0][1] + A[1][1]*B[1][1]]
            ]

        def power(M, p):
            result = [[1, 0], [0, 1]]  # Identity matrix
            while p:
                if p % 2:
                    result = multiply(result, M)
                M = multiply(M, M)
                p //= 2
            return result

        return power([[1, 1], [1, 0]], n)[0][1]


# --- LeetCode Submission ---
class Solution:
    def fib(self, n: int) -> int:
        if n <= 1:
            return n
        prev2, prev1 = 0, 1
        for _ in range(2, n + 1):
            prev2, prev1 = prev1, prev2 + prev1
        return prev1
