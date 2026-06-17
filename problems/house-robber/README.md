# House Robber

**LeetCode #198** | Medium | Dynamic Programming

## Problem Statement

You are a robber planning to rob houses along a street. Each house has a certain amount of money stashed. The only constraint stopping you from robbing all of them is that **adjacent houses are connected to a security system** — if two directly neighboring houses are broken into on the same night, the police are automatically alerted.

Given an integer array `nums` where `nums[i]` represents the amount of money in the `i`-th house, return the **maximum amount of money** you can rob tonight without alerting the police.

**Constraints:**
- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 400`

---

## Examples

### Example 1

**Input:** `nums = [1, 2, 3, 1]`
**Output:** `4`

**Trace:**
- At house 0 (value 1): rob it or skip it?
  - Rob house 0, skip house 1, rob house 2: `1 + 3 = 4`
  - Rob house 1, skip house 2, rob house 3: `2 + 1 = 3`
  - Rob house 0, skip houses 1-2, rob house 3: `1 + 1 = 2`
- Best: rob houses 0 and 2 for a total of **4**.

### Example 2

**Input:** `nums = [2, 7, 9, 3, 1]`
**Output:** `12`

**Trace:**
- Build the DP values step by step using `dp[i] = max(nums[i] + dp[i-2], dp[i-1])`:
  - `dp[0] = 2` (only one house, rob it)
  - `dp[1] = max(7 + 0, 2) = 7` (house 1 alone beats house 0 alone)
  - `dp[2] = max(9 + dp[0], dp[1]) = max(9 + 2, 7) = 11`
  - `dp[3] = max(3 + dp[1], dp[2]) = max(3 + 7, 11) = 11`
  - `dp[4] = max(1 + dp[2], dp[3]) = max(1 + 11, 11) = 12`
- Best: rob houses 0, 2, and 4 for a total of `2 + 9 + 1 = 12`.

### Example 3

**Input:** `nums = [5]`
**Output:** `5`

**Trace:**
- Only one house exists, so rob it. Total: **5**.

---

## Solutions

### Approach 1 — Naive Recursion

**Intuition**

At each house we face a binary choice: **take** it (add its value and skip the next house) or **skip** it (move to the next house). This naturally forms a recursion tree. For house `i`, the maximum loot is `max(nums[i] + rob(i - 2), rob(i - 1))`. The recursion starts from the last house and works backward to the base cases. Without caching, the same subproblems are solved exponentially many times.

**Algorithm**

1. Define a recursive function `rob(i)` that returns the max loot from houses `0..i`.
2. Base cases: if `i < 0`, return 0. If `i == 0`, return `nums[0]`.
3. Return `max(nums[i] + rob(i - 2), rob(i - 1))`.
4. Call `rob(n - 1)` where `n` is the length of `nums`.

**Code**

```python
class Solution:
    def rob(self, nums: list[int]) -> int:
        def helper(i):
            if i < 0:
                return 0
            if i == 0:
                return nums[0]
            return max(nums[i] + helper(i - 2), helper(i - 1))

        return helper(len(nums) - 1)
```

**Complexity**

- **Time: O(2^n)** — Each call branches into two subproblems, and without memoization the recursion tree has exponential nodes.
- **Space: O(n)** — The maximum recursion depth is `n`, one frame per house.

**When to use this approach**

- **Best when:** You need to demonstrate the core recurrence and the "skip or take" decision clearly, or the input is tiny.
- **Avoid when:** `n` is anything beyond trivially small. Even `n = 40` would be painfully slow.

---

### Approach 2 — Top-Down Memoization

**Intuition**

The naive recursion recomputes the same subproblems many times — `rob(3)` is needed by both `rob(4)` and `rob(5)`, for example. By caching each result the first time it is computed, we guarantee every subproblem is solved at most once. The recursion tree collapses into a linear chain of `n` unique calls.

**Algorithm**

1. Create a memo dictionary to store `rob(i)` results.
2. Before recursing, check if `i` is already in the memo. If so, return the cached value.
3. Otherwise, compute `max(nums[i] + rob(i - 2), rob(i - 1))`, store it, and return it.

**Code**

```python
class Solution:
    def rob(self, nums: list[int]) -> int:
        memo = {}

        def helper(i):
            if i < 0:
                return 0
            if i == 0:
                return nums[0]
            if i in memo:
                return memo[i]
            memo[i] = max(nums[i] + helper(i - 2), helper(i - 1))
            return memo[i]

        return helper(len(nums) - 1)
```

**Complexity**

- **Time: O(n)** — Each index from 0 to `n-1` is computed exactly once; subsequent lookups are O(1).
- **Space: O(n)** — The memo dictionary holds up to `n` entries, and the recursion stack can be up to `n` frames deep.

**When to use this approach**

- **Best when:** You want to preserve the top-down recursive thinking while eliminating redundant work, or when the subproblem space is sparse and not every index needs to be visited.
- **Avoid when:** Stack depth is a concern for very large inputs (though `n <= 100` here makes this a non-issue).

---

### Approach 3 — Bottom-Up with Constant Space (Optimal)

**Intuition**

The recurrence `dp[i] = max(nums[i] + dp[i-2], dp[i-1])` only ever looks at the two most recent results. There is no need to keep an entire array — two variables are enough. We iterate from left to right, and at each step we decide: is it better to take this house (adding its value to the best we could do two houses ago) or skip it (keeping the best from one house ago)?

**Algorithm**

1. Handle edge case: if `nums` has one element, return `nums[0]`.
2. Initialize `two_back = 0` (max loot before any house) and `one_back = nums[0]` (max loot through house 0).
3. For each house from index 1 to `n-1`:
   - Compute `current = max(nums[i] + two_back, one_back)`.
   - Slide the window: `two_back = one_back`, `one_back = current`.
4. Return `one_back`.

**Code**

```python
class Solution:
    def rob(self, nums: list[int]) -> int:
        two_back = 0
        one_back = nums[0]
        for i in range(1, len(nums)):
            current = max(nums[i] + two_back, one_back)
            two_back = one_back
            one_back = current
        return one_back
```

**Complexity**

- **Time: O(n)** — A single pass through the array, doing constant work per element.
- **Space: O(1)** — Only two variables are maintained regardless of input size.

**When to use this approach**

- **Best when:** You want the optimal solution for interviews. This is the cleanest and most efficient version.
- **Avoid when:** The recurrence depends on more than a fixed number of prior states (in that case, a full DP array or sliding window of size `k` is needed).

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Naive Recursion | O(2^n) | O(n) | Understanding the "skip or take" decision |
| Top-Down Memoization | O(n) | O(n) | Preserving recursive structure, sparse subproblems |
| Bottom-Up Constant Space | O(n) | O(1) | Optimal solution, interview default |

---

## Key Takeaway

House Robber is the canonical example of the **"skip or take" DP pattern**: at each element, you either include it in your answer (and skip the adjacent element) or exclude it. The recurrence `dp[i] = max(nums[i] + dp[i-2], dp[i-1])` captures this choice exactly. Because each state depends on only the two preceding states, the full DP array can always be compressed down to two variables. This same pattern appears in many problems — whenever you see "cannot select adjacent elements" combined with an optimization objective, think House Robber.

---

## Related Problems

- **[70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)** — Same two-state linear recurrence, but with addition instead of max.
- **[213. House Robber II](https://leetcode.com/problems/house-robber-ii/)** — Houses arranged in a circle; solve by running House Robber twice (exclude first house, then exclude last house).
- **[337. House Robber III](https://leetcode.com/problems/house-robber-iii/)** — Houses form a binary tree; combines tree DFS with the skip-or-take decision.
- **[740. Delete and Earn](https://leetcode.com/problems/delete-and-earn/)** — Reduces to House Robber after grouping values by number.
- **[746. Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/)** — Two-state linear DP with min instead of max.
