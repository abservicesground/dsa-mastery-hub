# House Robber II

**LeetCode #213** | Medium | Dynamic Programming

## Problem Statement

You are a robber planning to rob houses along a street. Each house has a certain amount of money stashed. All houses at this place are **arranged in a circle**, meaning the first house and the last house are adjacent.

As with the original House Robber problem, **adjacent houses are connected to a security system** — if two directly neighboring houses are broken into on the same night, the police are automatically alerted.

Given an integer array `nums` where `nums[i]` represents the amount of money in the `i`-th house, return the **maximum amount of money** you can rob tonight without alerting the police.

**Constraints:**
- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 1000`

---

## Examples

### Example 1

**Input:** `nums = [2, 3, 2]`
**Output:** `3`

**Trace:**
- Houses are in a circle: house 0 is adjacent to both house 1 and house 2.
- If we rob house 0 (value 2), we cannot rob house 1 or house 2 (both adjacent). Total: 2.
- If we rob house 1 (value 3), we cannot rob house 0 or house 2. Total: 3.
- If we rob house 2 (value 2), we cannot rob house 0 or house 1. Total: 2.
- Best: rob house 1 only for a total of **3**.

### Example 2

**Input:** `nums = [1, 2, 3, 1]`
**Output:** `4`

**Trace:**
- Houses in a circle: house 0 adjacent to house 3, house 1 adjacent to house 2.
- Run House Robber on `nums[0:3]` = `[1, 2, 3]`:
  - `dp[0] = 1`, `dp[1] = max(2, 1) = 2`, `dp[2] = max(3 + 1, 2) = 4` -> result: **4**
- Run House Robber on `nums[1:4]` = `[2, 3, 1]`:
  - `dp[0] = 2`, `dp[1] = max(3, 2) = 3`, `dp[2] = max(1 + 2, 3) = 3` -> result: **3**
- Maximum of 4 and 3 = **4**. Rob houses 0 and 2.

### Example 3

**Input:** `nums = [1]`
**Output:** `1`

**Trace:**
- Only one house exists. Rob it. Total: **1**.

---

## Solutions

### Approach 1 — DP Two Passes with Constant Space (Optimal)

**Intuition**

The circular arrangement means house 0 and house `n-1` are adjacent, so we cannot rob both. This constraint means every valid robbery plan either excludes house 0 or excludes house `n-1` (or both). We can therefore split the problem into two linear (non-circular) House Robber subproblems:

1. Rob from houses `0` to `n-2` (exclude the last house).
2. Rob from houses `1` to `n-1` (exclude the first house).

The answer is the maximum of these two results. Each subproblem is the classic House Robber (#198), which we solve with the space-optimized two-variable DP: `current = max(nums[i] + two_back, one_back)`.

**Algorithm**

1. Handle edge case: if `nums` has one element, return `nums[0]`.
2. Define a helper function `rob_linear(start, end)` that runs the standard House Robber DP on `nums[start..end]` using two variables (`one_back` and `two_back`).
3. Return `max(rob_linear(0, n-2), rob_linear(1, n-1))`.

**Code**

```python
class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def rob_linear(start: int, end: int) -> int:
            two_back = 0
            one_back = 0
            for i in range(start, end + 1):
                current = max(nums[i] + two_back, one_back)
                two_back = one_back
                one_back = current
            return one_back

        # Exclude the last house OR exclude the first house
        return max(rob_linear(0, len(nums) - 2),
                   rob_linear(1, len(nums) - 1))
```

**Complexity**

- **Time: O(n)** — Two linear passes through the array, each doing constant work per element.
- **Space: O(1)** — Only two variables maintained per pass, regardless of input size.

**When to use this approach**

- **Best when:** You want the optimal solution for interviews. This is the cleanest and most efficient version, directly building on the House Robber constant-space technique.
- **Avoid when:** Rarely avoided for this problem. This is the standard approach.

---

### Approach 2 — DP with Full Array

**Intuition**

This approach uses the same "two linear subproblems" insight but keeps the full DP array instead of compressing to two variables. This makes it easier to trace through the logic and understand which houses contribute to the optimal solution. The recurrence is the same: `dp[i] = max(nums[i] + dp[i-2], dp[i-1])`.

**Algorithm**

1. Handle edge case: if `nums` has one element, return `nums[0]`.
2. Define a helper function `rob_linear(start, end)` that:
   - Creates a DP array of size `end - start + 1`.
   - Sets `dp[0] = nums[start]` and `dp[1] = max(nums[start], nums[start + 1])`.
   - Fills `dp[i] = max(nums[start + i] + dp[i-2], dp[i-1])` for each subsequent index.
   - Returns `dp[-1]`.
3. Return `max(rob_linear(0, n-2), rob_linear(1, n-1))`.

**Code**

```python
class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])

        def rob_linear(start: int, end: int) -> int:
            length = end - start + 1
            dp = [0] * length
            dp[0] = nums[start]
            dp[1] = max(nums[start], nums[start + 1])
            for i in range(2, length):
                dp[i] = max(nums[start + i] + dp[i - 2], dp[i - 1])
            return dp[-1]

        return max(rob_linear(0, len(nums) - 2),
                   rob_linear(1, len(nums) - 1))
```

**Complexity**

- **Time: O(n)** — Two linear passes, constant work per element.
- **Space: O(n)** — The DP array stores one entry per house in each pass.

**When to use this approach**

- **Best when:** You want clearer traceability for debugging or explaining the solution. The full array makes it easy to inspect intermediate values and verify correctness.
- **Avoid when:** Space is a concern, or the interviewer expects the space-optimized version. The constant-space approach is strictly better in practice.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| DP Two Passes (constant space) | O(n) | O(1) | Optimal solution, interview default |
| DP with Full Array | O(n) | O(n) | Debugging, tracing intermediate DP values |

---

## Key Takeaway

House Robber II demonstrates how **circular DP reduces to two linear DP subproblems**. The circular constraint (first and last elements are adjacent) seems to add complexity, but it actually just means: either you exclude the first element or you exclude the last element. Run the simpler linear DP on each subarray and take the maximum. This "break the circle into two lines" technique applies to any circular arrangement where adjacent elements have constraints — the key insight is that in any valid solution, at least one of the two boundary elements must be excluded.

---

## Related Problems

- **[198. House Robber](https://leetcode.com/problems/house-robber/)** — The linear version of this problem; the helper function used here is exactly House Robber.
- **[337. House Robber III](https://leetcode.com/problems/house-robber-iii/)** — Houses form a binary tree; combines tree DFS with the skip-or-take decision.
- **[740. Delete and Earn](https://leetcode.com/problems/delete-and-earn/)** — Reduces to House Robber after grouping values by number.
- **[152. Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/)** — Another DP problem requiring careful state tracking across elements.
- **[1388. Pizza With 3n Slices](https://leetcode.com/problems/pizza-with-3n-slices/)** — A harder circular DP problem that generalizes the "cannot pick adjacent in a circle" constraint.
