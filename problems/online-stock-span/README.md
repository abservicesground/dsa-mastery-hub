# Online Stock Span (LeetCode #901)

## Problem Statement

Design a class that collects daily price quotes and returns the span of the current day's stock price.

## Solutions

### Approach 1 — Monotonic Stack

**Code**
```python
class StockSpanner:
    def __init__(self):
        self.stack = []

    def next(self, price):
        span = 1
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
        self.stack.append((price, span))
        return span
```

**Complexity**
- Time: O(1) amortized. Space: O(n).

## Related Problems

- [Daily Temperatures](../daily-temperatures/) — #739
