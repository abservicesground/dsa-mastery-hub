# Climbing Stairs

**LeetCode #70** | Easy | Dynamic Programming, Math

## Problem Statement

You are climbing a staircase that has `n` steps to reach the top. Each time you can climb either **1 step** or **2 steps**. Return the number of distinct ways you can climb to the top.

**Constraints:**
- `1 <= n <= 45`

---

## Examples

### Example 1

**Input:** `n = 2`
**Output:** `2`

**Trace:**
- From the ground, we can reach step 2 in two distinct ways:
  - 1 step + 1 step
  - 2 steps
- Total: 2 ways.

### Example 2

**Input:** `n = 3`
**Output:** `3`

**Trace:**
- From the ground, we can reach step 3 in three distinct ways:
  - 1 step + 1 step + 1 step
  - 1 step + 2 steps
  - 2 steps + 1 step
- Total: 3 ways.

### Example 3

**Input:** `n = 5`
**Output:** `8`

**Trace:**
- Build up from the base cases:
  - `dp[1] = 1` (one way to reach step 1)
  - `dp[2] = 2` (two ways to reach step 2)
  - `dp[3] = dp[2] + dp[1] = 2 + 1 = 3`
  - `dp[4] = dp[3] + dp[2] = 3 + 2 = 5`
  - `dp[5] = dp[4] + dp[3] = 5 + 3 = 8`
- Total: 8 ways.

---

## Solutions

### Approach 1 — Naive Recursion

**Intuition**

To reach step `n`, we must have come from either step `n-1` (taking 1 step) or step `n-2` (taking 2 steps). This gives us the recurrence `ways(n) = ways(n-1) + ways(n-2)`, which is identical to the Fibonacci sequence. A direct recursive implementation explores every branch of this tree, but many subproblems are solved repeatedly, leading to exponential time.

**Algorithm**

1. Base cases: if `n == 1`, return 1. If `n == 2`, return 2.
2. Recursively return `climbStairs(n - 1) + climbStairs(n - 2)`.

**Code**

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        if n == 2:
            return 2
        return self.climbStairs(n - 1) + self.climbStairs(n - 2)
```

**Complexity**

- **Time: O(2^n)** — The recursion tree branches twice at each level. The number of nodes roughly doubles with each increase in `n`, producing exponential growth.
- **Space: O(n)** — The maximum depth of the call stack is `n`, since each recursive call decrements `n` by at least 1.

**When to use this approach**

- **Best when:** You need to demonstrate the recurrence relation clearly, or `n` is tiny (< 20).
- **Avoid when:** `n` is moderate or large. Even `n = 45` (the upper constraint) would take an impractical amount of time.

---

### Approach 2 — Top-Down Memoization

**Intuition**

The naive recursion recalculates the same subproblems many times — for example, `climbStairs(3)` is computed once when solving `climbStairs(5)` and again when solving `climbStairs(4)`. By caching each result the first time we compute it, every subproblem is solved exactly once, collapsing the exponential tree into a linear chain of lookups.

**Algorithm**

1. Create a memo dictionary (or array) to store previously computed results.
2. Before recursing, check if `n` is already in the memo. If so, return the cached value.
3. Otherwise, compute `climbStairs(n - 1) + climbStairs(n - 2)`, store it in the memo, and return it.

**Code**

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}

        def dp(i):
            if i == 1:
                return 1
            if i == 2:
                return 2
            if i in memo:
                return memo[i]
            memo[i] = dp(i - 1) + dp(i - 2)
            return memo[i]

        return dp(n)
```

**Complexity**

- **Time: O(n)** — Each value from 1 to `n` is computed exactly once and then looked up in O(1) for any subsequent call.
- **Space: O(n)** — The memo dictionary stores up to `n` entries, and the recursion stack can be up to `n` frames deep.

**When to use this approach**

- **Best when:** You want to keep the top-down recursive structure (natural for problems where not all subproblems are needed), or when the recurrence is complex and harder to express iteratively.
- **Avoid when:** Stack depth is a concern (very large `n` may cause stack overflow in languages without tail-call optimization).

---

### Approach 3 — Bottom-Up Tabulation

**Intuition**

Instead of starting at `n` and recursing downward, start at the base cases and iteratively build up to `n`. This eliminates recursion overhead entirely and fills a table from left to right, guaranteeing that every value we need has already been computed when we need it.

**Algorithm**

1. Create an array `dp` of size `n + 1`.
2. Set `dp[1] = 1` and `dp[2] = 2`.
3. For each `i` from 3 to `n`, set `dp[i] = dp[i - 1] + dp[i - 2]`.
4. Return `dp[n]`.

**Code**

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        dp = [0] * (n + 1)
        dp[1] = 1
        dp[2] = 2
        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        return dp[n]
```

**Complexity**

- **Time: O(n)** — A single loop from 3 to `n`, doing constant work per iteration.
- **Space: O(n)** — The `dp` array stores `n + 1` values.

**When to use this approach**

- **Best when:** You prefer iterative code, want to avoid recursion stack limits, or need to inspect the full table of results (e.g., answering multiple queries).
- **Avoid when:** You only need the final answer and want to minimize memory usage.

---

### Approach 4 — Bottom-Up with Constant Space

**Intuition**

Looking at the tabulation approach, each `dp[i]` depends only on the two preceding values `dp[i-1]` and `dp[i-2]`. There is no need to keep the entire array — two variables are enough. This is exactly how you would compute the Fibonacci sequence by hand: keep the last two values, compute the next, and slide the window forward.

**Algorithm**

1. Handle base cases: if `n == 1`, return 1. If `n == 2`, return 2.
2. Initialize `two_back = 1` (ways to reach step 1) and `one_back = 2` (ways to reach step 2).
3. For each step from 3 to `n`:
   - Compute `current = one_back + two_back`.
   - Slide the window: `two_back = one_back`, `one_back = current`.
4. Return `one_back`.

**Code**

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1
        if n == 2:
            return 2
        two_back = 1
        one_back = 2
        for i in range(2, n):
            next_num = two_back + one_back
            two_back = one_back
            one_back = next_num
        return one_back
```

**Complexity**

- **Time: O(n)** — Same single loop as tabulation.
- **Space: O(1)** — Only two variables are maintained regardless of `n`.

**When to use this approach**

- **Best when:** You want optimal time *and* space. This is the ideal interview answer for Climbing Stairs and any linear-recurrence DP where each state depends on a fixed number of predecessors.
- **Avoid when:** The recurrence depends on a variable number of prior states (e.g., if you could take 1 to `k` steps, you would need a sliding window of size `k`).

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Naive Recursion | O(2^n) | O(n) | Understanding the recurrence |
| Top-Down Memoization | O(n) | O(n) | Complex recurrences, partial subproblem usage |
| Bottom-Up Tabulation | O(n) | O(n) | Iterative clarity, multi-query scenarios |
| Bottom-Up Constant Space | O(n) | O(1) | Optimal solution, interview default |

---

## Key Takeaway

Climbing Stairs is the **Fibonacci sequence in disguise**: `ways(n) = ways(n-1) + ways(n-2)` with base cases `ways(1) = 1`, `ways(2) = 2`. Recognizing this connection is the key insight. More broadly, this problem demonstrates the full DP optimization journey — from exponential recursion, to memoization, to tabulation, to constant-space iteration — a progression that applies to any problem whose recurrence depends on a fixed number of previous states.

---

## Related Problems

- **[509. Fibonacci Number](https://leetcode.com/problems/fibonacci-number/)** — The same recurrence with different base cases (`F(0) = 0`, `F(1) = 1`).
- **[746. Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/)** — Adds a cost array; the recurrence becomes `min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2])`.
- **[198. House Robber](https://leetcode.com/problems/house-robber/)** — Another linear DP with a two-state recurrence and constant-space optimization.
- **[1137. N-th Tribonacci Number](https://leetcode.com/problems/n-th-tribonacci-number/)** — Extends the pattern to three predecessors: `T(n) = T(n-1) + T(n-2) + T(n-3)`.
- **[91. Decode Ways](https://leetcode.com/problems/decode-ways/)** — Climbing Stairs with conditional branching (not every "2-step" is valid).
