# ============================================================
# Problem: Online Stock Span (LeetCode #901)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Monotonic Stack ---
# Time: O(1) amortized | Space: O(n)
class StockSpanner:
    def __init__(self):
        self.stack = []  # (price, span) in decreasing order

    def next(self, price: int) -> int:
        span = 1
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
        self.stack.append((price, span))
        return span
