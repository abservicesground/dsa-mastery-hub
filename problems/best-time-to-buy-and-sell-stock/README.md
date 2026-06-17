# 121. Best Time to Buy and Sell Stock

## Problem Statement

You are given an array `prices` where `prices[i]` is the price of a stock on the `i`-th day. You want to maximize profit by choosing a single day to buy and a single day to sell, with the sell day strictly after the buy day. Return the maximum profit achievable. If no profit is possible, return `0`.

**Constraints:**
- `1 <= prices.length <= 10^5`
- `0 <= prices[i] <= 10^4`

---

## Examples

### Example 1

```
Input:  prices = [7, 1, 5, 3, 6, 4]
Output: 5
```

**Trace:**

| Day | Price | Action            | Note                                      |
|-----|-------|-------------------|--------------------------------------------|
| 0   | 7     | Consider buying   | Only option so far                         |
| 1   | 1     | Buy here          | Lowest price seen: 1                       |
| 2   | 5     | Consider selling  | Profit = 5 - 1 = 4                        |
| 3   | 3     | Consider selling  | Profit = 3 - 1 = 2 (worse than 4)         |
| 4   | 6     | Sell here         | Profit = 6 - 1 = **5** (new best)         |
| 5   | 4     | Consider selling  | Profit = 4 - 1 = 3 (worse than 5)         |

Best profit: buy on day 1 (price 1), sell on day 4 (price 6) = **5**.

### Example 2

```
Input:  prices = [7, 6, 4, 3, 1]
Output: 0
```

**Trace:**

| Day | Price | Min So Far | Profit If Sold Today | Max Profit |
|-----|-------|------------|----------------------|------------|
| 0   | 7     | 7          | 0                    | 0          |
| 1   | 6     | 6          | 0                    | 0          |
| 2   | 4     | 4          | 0                    | 0          |
| 3   | 3     | 3          | 0                    | 0          |
| 4   | 1     | 1          | 0                    | 0          |

Prices only decrease, so no profitable transaction exists. Return **0**.

---

## Solutions

### Approach 1 -- Brute Force

**Intuition**

Try every possible (buy day, sell day) pair where the sell day comes after the buy day. Compute the profit for each pair and track the maximum. This directly models the problem definition without any optimization.

**Algorithm**

1. Initialize `max_profit = 0`.
2. For each index `i` from `0` to `n-2` (potential buy day):
   a. For each index `j` from `i+1` to `n-1` (potential sell day):
      - Compute `profit = prices[j] - prices[i]`.
      - If `profit > max_profit`, update `max_profit`.
3. Return `max_profit`.

**Code**

```python
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        for i in range(len(prices)):
            for j in range(i + 1, len(prices)):
                profit = prices[j] - prices[i]
                if profit > 0:
                    max_profit = max(max_profit, profit)
        return max_profit
```

**Complexity**

- **Time: O(n^2)** -- The outer loop runs `n` iterations. For each, the inner loop runs up to `n-1` iterations. Total comparisons: `n*(n-1)/2`, which is O(n^2).
- **Space: O(1)** -- Only scalar variables (`max_profit`, `profit`) are used regardless of input size.

**When to use this approach**

Use when the input is very small (n < 1000) and you need a quick, correct implementation without reasoning about optimization. Also useful as a reference solution to validate the output of optimized approaches during testing.

---

### Approach 2 -- Kadane's Variant (Track Minimum Price)

**Intuition**

The maximum profit ending at any day `j` equals `prices[j] - min(prices[0..j-1])`. Instead of rechecking all previous days, maintain a running minimum. This is analogous to Kadane's algorithm for maximum subarray: the "best ending here" depends only on the current element and one accumulated value (here, the minimum price rather than a running sum).

**Algorithm**

1. Initialize `min_price = infinity` and `max_profit = 0`.
2. For each `price` in `prices`:
   a. Compute `profit = price - min_price` (best profit if selling today).
   b. Update `min_price = min(min_price, price)` (track cheapest buy option).
   c. Update `max_profit = max(max_profit, profit)` (track best result).
3. Return `max_profit`.

**Code**

```python
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float('inf')
        max_profit = 0
        for price in prices:
            profit = price - min_price
            min_price = min(price, min_price)
            max_profit = max(profit, max_profit)
        return max_profit
```

**Complexity**

- **Time: O(n)** -- Single pass through the array. Each iteration performs exactly 3 comparisons/assignments, so total work is `3n`, which is O(n).
- **Space: O(1)** -- Two scalar variables (`min_price`, `max_profit`) regardless of input size.

**When to use this approach**

Use as the default approach for this problem and any variant that asks for maximum single-transaction profit. It is optimal in both time and space. Prefer this when the problem involves a single buy-sell transaction, since the logic is simpler than the two-pointer formulation.

---

### Approach 3 -- Sliding Window / Two Pointer

**Intuition**

Use two pointers: `left` (buy day) and `right` (sell day). Advance `right` to explore sell candidates. When `prices[right] < prices[left]`, the current buy price is no longer optimal -- move `left` to `right` because any future sell day would pair better with this lower price. This is a sliding window where the window represents the range between the current best buy and the current sell candidate.

**Algorithm**

1. Initialize `left = 0` (buy pointer), `right = 1` (sell pointer), `max_profit = 0`.
2. While `right < len(prices)`:
   a. If `prices[right] > prices[left]`:
      - Compute `profit = prices[right] - prices[left]`.
      - Update `max_profit = max(max_profit, profit)`.
   b. Else (sell price is not higher than buy price):
      - Move `left` to `right` (found a cheaper or equal buy candidate).
   c. Advance `right` by 1.
3. Return `max_profit`.

**Code**

```python
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0   # buy pointer
        right = 1  # sell pointer
        max_profit = 0

        while right < len(prices):
            if prices[right] > prices[left]:
                profit = prices[right] - prices[left]
                max_profit = max(max_profit, profit)
            else:
                # Found a price <= current buy price; reset buy pointer
                left = right
            right += 1

        return max_profit
```

**Complexity**

- **Time: O(n)** -- Each pointer moves forward only; `right` advances every iteration, `left` jumps forward at most `n-1` times total. The loop runs exactly `n-1` iterations.
- **Space: O(1)** -- Three scalar variables (`left`, `right`, `max_profit`).

**When to use this approach**

Use when you want to frame the problem as a sliding window, which makes it easier to extend to related window-based problems (e.g., "minimum window substring" or "longest substring without repeating characters"). Also useful in interviews to demonstrate the sliding window pattern explicitly, since the two-pointer movement logic is visible in the code structure.

---

## Approach Comparison

| Approach                          | Time   | Space | Strengths                                               | Weaknesses                              |
|-----------------------------------|--------|-------|---------------------------------------------------------|-----------------------------------------|
| Brute Force                       | O(n^2) | O(1)  | Trivial to implement and verify                         | TLE on n = 10^5 (~5 billion ops)        |
| Kadane's Variant (Min Price)      | O(n)   | O(1)  | Minimal code, single pass, no pointer management        | Less obvious connection to window/DP    |
| Sliding Window / Two Pointer      | O(n)   | O(1)  | Explicit window structure, extends to window problems   | Slightly more code and branching logic  |

---

## Key Takeaway

This problem reduces to "find the maximum difference `prices[j] - prices[i]` where `j > i`." The core insight is that you never need to look backward: the best buy price for any future sell day is the minimum price seen so far. Recognizing this "track a running extreme" pattern unlocks O(n) solutions for an entire family of problems (maximum subarray, best time to buy/sell with cooldown, trapping rain water). In an interview, start by stating the brute force, then explain why tracking the minimum eliminates the inner loop.

---

## Related Problems

- **122. Best Time to Buy and Sell Stock II** -- Multiple transactions allowed; greedy accumulation of all upward slopes.
- **123. Best Time to Buy and Sell Stock III** -- At most 2 transactions; requires state-machine DP with 4 states.
- **53. Maximum Subarray (Kadane's Algorithm)** -- Same "best ending here" structure; transform stock prices to daily changes and this becomes identical.
- **42. Trapping Rain Water** -- Also uses "running min/max from each direction" to compute per-element contributions.
- **239. Sliding Window Maximum** -- Sliding window with a monotonic structure; extends the two-pointer intuition from Approach 3.
