# ============================================================
# Problem: Best Time to Buy and Sell Stock II (LeetCode #122)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Greedy (Collect Every Upswing) ---
# Time: O(n) | Space: O(1)
class GreedySolution:
    def maxProfit(self, prices: list[int]) -> int:
        total_profit = 0
        for i in range(1, len(prices)):
            # If price went up, take that profit
            if prices[i] > prices[i - 1]:
                total_profit += prices[i] - prices[i - 1]
        return total_profit


# --- Approach 2: DP (State Machine) ---
# Time: O(n) | Space: O(1)
class DPSolution:
    def maxProfit(self, prices: list[int]) -> int:
        # hold = max profit when holding a stock
        # cash = max profit when not holding
        hold = -prices[0]
        cash = 0
        for i in range(1, len(prices)):
            new_hold = max(hold, cash - prices[i])   # Keep holding or buy today
            new_cash = max(cash, hold + prices[i])    # Stay in cash or sell today
            hold, cash = new_hold, new_cash
        return cash


# --- LeetCode Submission ---
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        return sum(max(0, prices[i] - prices[i - 1]) for i in range(1, len(prices)))
