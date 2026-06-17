# Best Time to Buy and Sell Stock II (LeetCode #122)

## Problem Statement

You are given an integer array `prices` where `prices[i]` is the price of a stock on day i. On each day you can decide to buy and/or sell the stock. You can hold at most one share at a time, but you can buy and sell on the same day. Find the maximum profit you can achieve.

**Constraints:**
- 1 ≤ prices.length ≤ 3 × 10⁴
- 0 ≤ prices[i] ≤ 10⁴

## Examples

**Example 1:**
```
Input: prices = [7,1,5,3,6,4]
Output: 7

Buy day 2 (1), sell day 3 (5) → profit 4.
Buy day 4 (3), sell day 5 (6) → profit 3.
Total: 7.
```

**Example 2:**
```
Input: prices = [1,2,3,4,5]
Output: 4

Buy day 1 (1), sell day 5 (5) → profit 4.
Equivalently: collect every daily increase: 1+1+1+1 = 4.
```

## Solutions

### Approach 1 — Greedy (Collect Every Upswing)

**Intuition**
Since we can trade unlimited times, the optimal strategy is to capture every price increase. Any multi-day upswing can be decomposed into consecutive daily gains, so we simply sum all positive daily differences.

**Algorithm**
1. Iterate from day 1 to n-1.
2. If prices[i] > prices[i-1], add the difference to profit.
3. Return total profit.

**Code**
```python
def maxProfit(self, prices):
    return sum(max(0, prices[i] - prices[i-1]) for i in range(1, len(prices)))
```

**Complexity**
- Time: O(n) — single pass.
- Space: O(1).

**When to use this approach**
- Best when: you want the simplest solution. This is a one-liner in Python.
- Avoid when: the problem adds constraints like cooldowns or transaction fees (need DP).

---

### Approach 2 — DP (State Machine)

**Intuition**
Model two states: "holding" and "not holding." At each day, transition between states optimally. This generalizes to variants with cooldowns, fees, or limited transactions.

**Algorithm**
1. Initialize: hold = -prices[0], cash = 0.
2. For each day: update hold = max(hold, cash - price), cash = max(cash, hold + price).
3. Return cash.

**Code**
```python
def maxProfit(self, prices):
    hold, cash = -prices[0], 0
    for i in range(1, len(prices)):
        hold, cash = max(hold, cash - prices[i]), max(cash, hold + prices[i])
    return cash
```

**Complexity**
- Time: O(n).
- Space: O(1).

**When to use this approach**
- Best when: the problem has additional constraints (cooldown, fee, limited k transactions) — this framework extends naturally.
- Avoid when: the greedy approach works and is simpler.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Greedy | O(n) | O(1) | Simplest, unlimited transactions |
| DP State Machine | O(n) | O(1) | Generalizes to all stock variants |

## Key Takeaway

With unlimited transactions, greedy "take every profit" is optimal because every multi-day gain decomposes into daily gains. The DP state machine framework (hold/cash states) is more important to learn — it's the unified approach for all "Best Time to Buy and Sell Stock" variants (I through IV, with cooldown, with fee).

## Related Problems

- [Best Time to Buy and Sell Stock](../best-time-to-buy-and-sell-stock/) — #121 — One transaction only
- [Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) — #309
- [Best Time to Buy and Sell Stock with Transaction Fee](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/) — #714
- [Best Time to Buy and Sell Stock III](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/) — #123
- [Maximum Subarray](../maximum-subarray/) — #53
