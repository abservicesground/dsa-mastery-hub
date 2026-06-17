# =============================================================================
# 121. Best Time to Buy and Sell Stock
# =============================================================================
# Baseline solutions by Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
#
# Additional approaches, inline commentary, and trade-off analysis
# added as part of the DSA Mastery Hub project.
# =============================================================================

from typing import List


# -----------------------------------------------------------------------------
# Approach 1: Brute Force — O(n^2) time, O(1) space
# -----------------------------------------------------------------------------
# Try every (buy, sell) pair. Simple and correct, but too slow for n = 10^5.

class BruteForceSolution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0

        for buy_day in range(len(prices)):
            for sell_day in range(buy_day + 1, len(prices)):
                profit = prices[sell_day] - prices[buy_day]
                # Only consider profitable transactions
                if profit > 0:
                    max_profit = max(max_profit, profit)

        return max_profit


# -----------------------------------------------------------------------------
# Approach 2: Kadane's Variant (Track Minimum Price) — O(n) time, O(1) space
# -----------------------------------------------------------------------------
# At each day, the best profit from selling today = today's price minus the
# lowest price seen on any previous day. Track that minimum as we go.

class KadaneVariantSolution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float('inf')  # cheapest price seen so far
        max_profit = 0            # best profit found so far

        for price in prices:
            profit = price - min_price       # profit if we sell at today's price
            min_price = min(price, min_price) # update cheapest buy option
            max_profit = max(profit, max_profit)  # update best result

        return max_profit


# -----------------------------------------------------------------------------
# Approach 3: Sliding Window / Two Pointer — O(n) time, O(1) space
# -----------------------------------------------------------------------------
# left = buy candidate, right = sell candidate. When we find a price lower
# than our buy price, we move the buy pointer forward — any future sell pairs
# better with the cheaper buy.

class SlidingWindowSolution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0   # buy pointer: index of current best buy candidate
        right = 1  # sell pointer: scans forward looking for profitable sells
        max_profit = 0

        while right < len(prices):
            if prices[right] > prices[left]:
                # Profitable: compute and possibly update best
                profit = prices[right] - prices[left]
                max_profit = max(max_profit, profit)
            else:
                # Current sell price <= buy price — this becomes
                # the new buy candidate since it's cheaper (or equal)
                left = right

            right += 1  # always advance the sell pointer

        return max_profit
