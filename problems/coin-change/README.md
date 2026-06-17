# Coin Change

**LeetCode #322** | Medium | Dynamic Programming

## Problem Statement

You are given an integer array `coins` representing coin denominations and an integer `amount` representing a target sum. Return the **fewest number of coins** needed to make up that amount. If no combination of coins can produce the target amount, return `-1`.

You may use each coin denomination an **unlimited** number of times.

**Constraints:**
- `1 <= coins.length <= 12`
- `1 <= coins[i] <= 2^31 - 1`
- `0 <= amount <= 10^4`

---

## Examples

### Example 1

**Input:** `coins = [1, 5, 10]`, `amount = 12`
**Output:** `3`

**Trace:**
- We want the fewest coins to make 12.
- Try using a 10-cent coin: remaining = 12 - 10 = 2.
- No 5-cent or 10-cent coin fits into 2, so use two 1-cent coins: 2 - 1 - 1 = 0.
- Total coins used: 10 + 1 + 1 = 3 coins.
- No combination uses fewer: 5 + 5 + 1 + 1 = 4 coins, 1 x 12 = 12 coins, etc.
- Answer: 3.

### Example 2

**Input:** `coins = [1, 5, 10]`, `amount = 11`
**Output:** `3`

**Trace:**
- Bottom-up DP table construction for `dp[0..11]`:
  - `dp[0] = 0` (zero coins needed for amount 0)
  - `dp[1] = dp[1-1] + 1 = dp[0] + 1 = 1` (use coin 1)
  - `dp[2] = dp[2-1] + 1 = dp[1] + 1 = 2`
  - `dp[3] = 3`, `dp[4] = 4`
  - `dp[5] = min(dp[5-1]+1, dp[5-5]+1) = min(5, 1) = 1` (use coin 5)
  - `dp[6] = min(dp[5]+1, dp[1]+1) = min(2, 2) = 2`
  - `dp[10] = min(dp[9]+1, dp[5]+1, dp[0]+1) = min(5, 2, 1) = 1` (use coin 10)
  - `dp[11] = min(dp[10]+1, dp[6]+1, dp[1]+1) = min(2, 3, 2) = 2`
- Answer: 2. Wait — let's verify: 10 + 1 = 11 using 2 coins. Answer: 2.

### Example 3

**Input:** `coins = [2]`, `amount = 3`
**Output:** `-1`

**Trace:**
- The only coin is 2. We can make 0, 2, 4, 6, ... but never an odd amount.
- 3 is odd, so no combination of 2-cent coins sums to 3.
- Answer: -1.

---

## Solutions

### Approach 1 — Brute Force Recursion

**Intuition**

At each step, try every coin denomination. If we use coin `c`, we reduce the problem to `coinChange(amount - c)` and add 1 to account for the coin we just used. We take the minimum across all coin choices. This explores every possible combination, leading to an exponential number of recursive calls because the same subproblems are solved over and over.

**Algorithm**

1. Base cases: if `amount == 0`, return 0 (no coins needed). If `amount < 0`, return -1 (invalid).
2. For each coin in `coins`, recursively solve for `amount - coin`.
3. Among all valid recursive results (not -1), return the minimum plus 1.
4. If no coin leads to a valid solution, return -1.

**Code**

```python
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        if amount == 0:
            return 0
        if amount < 0:
            return -1
        min_coins = float('inf')
        for coin in coins:
            result = self.coinChange(coins, amount - coin)
            if result != -1:
                min_coins = min(min_coins, result + 1)
        return min_coins if min_coins != float('inf') else -1
```

**Complexity**

- **Time: O(coins^amount)** — In the worst case (e.g., coin = 1), the recursion tree has depth `amount` and branches `len(coins)` ways at each node, producing up to `len(coins)^amount` nodes.
- **Space: O(amount)** — The maximum recursion depth equals `amount` (taking the smallest coin repeatedly).

**When to use this approach**

- **Best when:** You need to clearly demonstrate the decision tree, or the amount is extremely small.
- **Avoid when:** The amount is more than ~15-20. Exponential blowup makes this impractical for the given constraint of `amount <= 10^4`.

---

### Approach 2 — Top-Down Memoization

**Intuition**

The brute force recursion revisits the same remaining amounts many times. For example, when `coins = [1, 2, 5]` and `amount = 11`, the subproblem `coinChange(6)` is reached via many different paths (e.g., 11->10->...->6, 11->9->...->6). By caching the result for each amount the first time we compute it, we ensure every subproblem is solved at most once. There are `amount` possible subproblems, and each considers all `len(coins)` denominations, giving O(coins * amount) total work.

**Algorithm**

1. Create a memo dictionary mapping each amount to its minimum coin count.
2. Define a recursive helper `dp(remaining)`:
   - If `remaining == 0`, return 0.
   - If `remaining < 0`, return -1.
   - If `remaining` is in the memo, return the cached value.
   - Try every coin, recursively solve `dp(remaining - coin)`, track the minimum.
   - Store and return the result.
3. Call `dp(amount)`.

**Code**

```python
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        memo = {}

        def dp(remaining):
            if remaining == 0:
                return 0
            if remaining < 0:
                return -1
            if remaining in memo:
                return memo[remaining]
            min_coins = float('inf')
            for coin in coins:
                result = dp(remaining - coin)
                if result != -1:
                    min_coins = min(min_coins, result + 1)
            memo[remaining] = min_coins if min_coins != float('inf') else -1
            return memo[remaining]

        return dp(amount)
```

**Complexity**

- **Time: O(coins * amount)** — There are `amount` unique subproblems, and each evaluates all `len(coins)` denominations in O(1) per coin.
- **Space: O(amount)** — The memo stores up to `amount` entries, and the recursion stack can be up to `amount` frames deep.

**When to use this approach**

- **Best when:** The recursive structure is natural to think about, or when only a subset of subproblems are actually needed (sparse reachability).
- **Avoid when:** Stack depth is a concern. With `amount` up to 10^4, Python's default recursion limit (1000) will need to be increased.

---

### Approach 3 — Bottom-Up Dynamic Programming (Tabulation)

**Intuition**

Instead of recursing from the target amount downward, build a table `dp` from 0 upward. `dp[i]` stores the minimum number of coins needed to make amount `i`. For each amount from 1 to `amount`, we check every coin: if `coin <= i` and `dp[i - coin]` is valid (not infinity), then we can reach amount `i` using one more coin than `dp[i - coin]`. We take the minimum across all coins. This eliminates recursion entirely and fills every cell exactly once.

**Algorithm**

1. Create array `dp` of size `amount + 1`, initialized to `amount + 1` (a value larger than any valid answer, acting as infinity).
2. Set `dp[0] = 0` (zero coins needed for amount 0).
3. For each `i` from 1 to `amount`:
   - For each `coin` in `coins`:
     - If `coin <= i`, set `dp[i] = min(dp[i], dp[i - coin] + 1)`.
4. Return `dp[amount]` if it is still `<= amount`, otherwise return -1.

**Code**

```python
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0
        for i in range(1, amount + 1):
            for coin in coins:
                if coin <= i:
                    dp[i] = min(dp[i], dp[i - coin] + 1)
        return dp[amount] if dp[amount] <= amount else -1
```

**Complexity**

- **Time: O(coins * amount)** — Two nested loops: the outer runs `amount` times, the inner runs `len(coins)` times.
- **Space: O(amount)** — The `dp` array has `amount + 1` entries.

**When to use this approach**

- **Best when:** You want clean iterative code with no recursion overhead, or you need to answer multiple queries on the same coin set (the full table is available).
- **Avoid when:** Memory is extremely constrained and `amount` is very large — though O(amount) space is typically acceptable.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Brute Force Recursion | O(coins^amount) | O(amount) | Understanding the decision tree |
| Top-Down Memoization | O(coins * amount) | O(amount) | Recursive thinking, sparse subproblems |
| Bottom-Up Tabulation | O(coins * amount) | O(amount) | Optimal iterative solution, interview default |

---

## Key Takeaway

Coin Change is the classic **unbounded knapsack** problem: you have unlimited copies of each item (coin), a capacity (amount), and you want to optimize an objective (minimize coins). The unbounded knapsack pattern shows up whenever you can reuse items and need to fill or reach a target. The key recurrence is `dp[i] = min(dp[i], dp[i - coin] + 1)` for each coin, mirroring the general unbounded knapsack transition `dp[i] = optimize(dp[i], dp[i - weight] + value)`. Recognizing this pattern lets you immediately write the O(coins * amount) bottom-up solution.

---

## Related Problems

- **[518. Coin Change II](https://leetcode.com/problems/coin-change-ii/)** — Same setup but counts the *number* of combinations rather than minimizing coins (unbounded knapsack counting variant).
- **[70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)** — A simplified version where coins = [1, 2] and you count ways instead of minimizing.
- **[279. Perfect Squares](https://leetcode.com/problems/perfect-squares/)** — Fewest perfect squares that sum to `n`; same recurrence with coins = [1, 4, 9, 16, ...].
- **[983. Minimum Cost For Tickets](https://leetcode.com/problems/minimum-cost-for-tickets/)** — Minimize cost using travel passes of different durations; same DP structure with variable "coin" sizes and costs.
- **[377. Combination Sum IV](https://leetcode.com/problems/combination-sum-iv/)** — Count permutations that sum to a target; same coin model but order matters.
