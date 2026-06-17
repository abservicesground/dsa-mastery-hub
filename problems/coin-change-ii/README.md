# Coin Change II (LeetCode #518)

## Problem Statement

Given coins and an amount, return the number of combinations that make up that amount. Unlimited supply of each coin.

## Solutions

### Approach 1 — DP (Unbounded Knapsack)

**Intuition:** dp[j] = number of ways to make amount j. Process coins in outer loop to avoid counting permutations.

**Code**
```python
def change(self, amount, coins):
    dp = [0] * (amount + 1)
    dp[0] = 1
    for coin in coins:
        for j in range(coin, amount + 1):
            dp[j] += dp[j - coin]
    return dp[amount]
```

**Complexity:** Time O(n × amount), Space O(amount).

## Key Takeaway

The outer loop over coins (not amounts) ensures we count combinations, not permutations. Each coin is considered once per "layer," avoiding [1,2] and [2,1] being counted separately.

## Related Problems
- [Coin Change](../coin-change/) — #322 — Min coins
- [Target Sum](../target-sum/) — #494
- [Combination Sum](../combination-sum/) — #39
