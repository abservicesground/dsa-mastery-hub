# ============================================================
# Problem: Best Time to Buy and Sell Stock with Cooldown (LeetCode #309)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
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
