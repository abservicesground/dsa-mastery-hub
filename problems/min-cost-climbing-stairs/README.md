# Min Cost Climbing Stairs (LeetCode #746)

## Problem Statement

Given an integer array `cost` where `cost[i]` is the cost of the i-th step, once you pay the cost you can climb 1 or 2 steps. You can start from step 0 or step 1. Return the minimum cost to reach the top of the floor (past the last step).

**Constraints:**
- 2 ≤ cost.length ≤ 1000
- 0 ≤ cost[i] ≤ 999

## Examples

**Example 1:**
```
Input: cost = [10,15,20]
Output: 15
Start at step 1 (cost 15), jump 2 steps to the top.
```

**Example 2:**
```
Input: cost = [1,100,1,1,1,100,1,1,100,1]
Output: 6
Start at step 0 → step 2 → step 3 → step 4 → step 6 → step 7 → top. Costs: 1+1+1+1+1+1 = 6.
```

## Solutions

### Approach 1 — Bottom-Up DP (O(1) Space)

**Intuition**
To reach step i, you came from step i-1 or i-2. The minimum cost to reach step i is `cost[i] + min(dp[i-1], dp[i-2])`. Since we only need the last two values, use two variables.

**Algorithm**
1. Initialize two variables for the cost to reach the two most recent steps.
2. Iterate from step 2 to n, updating the minimum cost.
3. Return the value at step n (the top, past the last step).

**Code**
```python
def minCostClimbingStairs(self, cost):
    prev2, prev1 = cost[0], cost[1]
    for i in range(2, len(cost)):
        current = cost[i] + min(prev1, prev2)
        prev2, prev1 = prev1, current
    return min(prev1, prev2)
```

**Complexity**
- Time: O(n) — single pass.
- Space: O(1) — two variables.

**When to use this approach**
- Best when: optimal solution. Always prefer this.
- Avoid when: the full DP array is easier to debug during development.

---

### Approach 2 — Bottom-Up DP (Array)

**Intuition**
Same recurrence but store all values in an array. Easier to visualize and debug.

**Code**
```python
def minCostClimbingStairs(self, cost):
    n = len(cost)
    dp = [0] * (n + 1)
    for i in range(2, n + 1):
        dp[i] = min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2])
    return dp[n]
```

**Complexity**
- Time: O(n). Space: O(n).

**When to use this approach**
- Best when: debugging or learning DP.
- Avoid when: space optimization is needed.

---

### Approach 3 — Top-Down DP (Memoization)

**Intuition**
Recursive approach: the cost to reach step i is `min(solve(i-1) + cost[i-1], solve(i-2) + cost[i-2])`. Cache results to avoid recomputation.

**Code**
```python
def minCostClimbingStairs(self, cost):
    from functools import lru_cache
    n = len(cost)
    @lru_cache(maxsize=None)
    def dp(i):
        if i <= 1: return 0
        return min(dp(i-1) + cost[i-1], dp(i-2) + cost[i-2])
    return dp(n)
```

**Complexity**
- Time: O(n). Space: O(n) — cache + recursion stack.

**When to use this approach**
- Best when: top-down thinking feels more natural for the problem.
- Avoid when: iterative is simpler here.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Bottom-Up (O(1) space) | O(n) | O(1) | Optimal |
| Bottom-Up (Array) | O(n) | O(n) | Learning, debugging |
| Top-Down | O(n) | O(n) | Recursive thinkers |

## Key Takeaway

This is a textbook introductory DP problem. The key pattern is: "at each step, I came from one of K previous states — take the min cost." The space optimization from array to two variables is a technique that applies to any DP where the recurrence only depends on a fixed window of previous states (Fibonacci, House Robber, Climbing Stairs).

## Related Problems

- [Climbing Stairs](../climbing-stairs/) — #70 — Same structure, no costs
- [House Robber](../house-robber/) — #198 — Same DP pattern with skip logic
- [House Robber II](../house-robber-ii/) — #213
- [Fibonacci Number](../fibonacci-number/) — #509
- [Coin Change](../coin-change/) — #322
