"""
Coin Change — LeetCode #322 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches, progressing from brute force recursion
to optimal bottom-up dynamic programming.
"""


# ==============================================================================
# Approach 1: Brute Force Recursion
# ==============================================================================
# Time:  O(coins^amount) — tree branches len(coins) ways at each of ~amount levels
# Space: O(amount)       — maximum recursion depth equals amount

class BruteForceRecursiveSolution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        # Base case: exact change achieved
        if amount == 0:
            return 0
        # Base case: overshot — this path is invalid
        if amount < 0:
            return -1

        min_coins = float('inf')
        for coin in coins:
            # Try using this coin and solve the smaller subproblem
            result = self.coinChange(coins, amount - coin)
            if result != -1:
                min_coins = min(min_coins, result + 1)  # +1 for the coin we just used

        # If no coin led to a valid combination, return -1
        return min_coins if min_coins != float('inf') else -1


# ==============================================================================
# Approach 2: Top-Down Memoization
# ==============================================================================
# Time:  O(coins * amount) — at most `amount` subproblems, each checks all coins
# Space: O(amount)         — memo dictionary + recursion stack

class TopDownMemoizationSolution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        memo = {}  # cache: remaining amount -> minimum coins needed

        def dp(remaining):
            # Base case: exact change achieved
            if remaining == 0:
                return 0
            # Base case: overshot
            if remaining < 0:
                return -1
            # Return cached result if we've already solved this subproblem
            if remaining in memo:
                return memo[remaining]

            min_coins = float('inf')
            for coin in coins:
                result = dp(remaining - coin)
                if result != -1:
                    min_coins = min(min_coins, result + 1)

            # Cache the result before returning
            memo[remaining] = min_coins if min_coins != float('inf') else -1
            return memo[remaining]

        return dp(amount)


# ==============================================================================
# Approach 3: Bottom-Up Dynamic Programming (Tabulation)
# ==============================================================================
# Time:  O(coins * amount) — two nested loops: amount outer, coins inner
# Space: O(amount)         — dp array of size amount + 1

class BottomUpTabulationSolution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        # Initialize dp with amount+1 (acts as infinity since answer <= amount)
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0  # zero coins needed to make amount 0

        for i in range(1, amount + 1):
            for coin in coins:
                if coin <= i:
                    # Use this coin: 1 coin + best solution for remainder
                    dp[i] = min(dp[i], dp[i - coin] + 1)

        # If dp[amount] was never updated, no valid combination exists
        return dp[amount] if dp[amount] <= amount else -1


# ==============================================================================
# LeetCode submission (uses the optimal bottom-up tabulation approach)
# ==============================================================================

class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0
        for i in range(1, amount + 1):
            for coin in coins:
                if coin <= i:
                    dp[i] = min(dp[i], dp[i - coin] + 1)
        return dp[amount] if dp[amount] <= amount else -1
