# Best Time to Buy and Sell Stock with Cooldown (LeetCode #309)

## Problem Statement

You may complete as many transactions as you like but after selling, you must wait one day before buying again.

## Solutions

### Approach 1 — State Machine DP

**Intuition:** Three states: held, sold, rest. Transition: held→sold (sell), rest→held (buy), sold→rest (cooldown).

**Code**
```python
def maxProfit(self, prices):
    if not prices: return 0
    held = -prices[0]
    sold = 0
    rest = 0
    for price in prices[1:]:
        prev_held = held
        held = max(held, rest - price)
        rest = max(rest, sold)
        sold = prev_held + price
    return max(sold, rest)
```

**Complexity:** Time O(n), Space O(1).

## Related Problems
- [Best Time to Buy and Sell Stock](../best-time-to-buy-and-sell-stock/) — #121
- [Best Time to Buy and Sell Stock II](../best-time-to-buy-and-sell-stock-ii/) — #122
