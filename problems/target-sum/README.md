# Target Sum (LeetCode #494)

## Problem Statement

Given an integer array `nums` and an integer `target`, assign + or - to each element to make the sum equal target. Return the number of different ways.

**Constraints:**
- 1 ≤ nums.length ≤ 20
- 0 ≤ nums[i] ≤ 1000
- 0 ≤ sum(nums[i]) ≤ 1000
- -1000 ≤ target ≤ 1000

## Examples

**Example 1:**
```
Input: nums = [1,1,1,1,1], target = 3
Output: 5
-1+1+1+1+1 = 3, +1-1+1+1+1 = 3, +1+1-1+1+1 = 3, +1+1+1-1+1 = 3, +1+1+1+1-1 = 3
```

## Solutions

### Approach 1 — DP (Subset Sum Reduction)

**Intuition**
Let P = subset assigned +, N = subset assigned -. Then P - N = target and P + N = total. So P = (total + target) / 2. This reduces to "count subsets with sum P" — a standard 0/1 knapsack.

**Algorithm**
1. Compute total = sum(nums). If (total + target) is odd or |target| > total, return 0.
2. Find how many subsets sum to (total + target) // 2 using DP.

**Code**
```python
def findTargetSumWays(self, nums, target):
    total = sum(nums)
    if (total + target) % 2 != 0 or abs(target) > total:
        return 0
    subset_sum = (total + target) // 2
    dp = [0] * (subset_sum + 1)
    dp[0] = 1
    for num in nums:
        for s in range(subset_sum, num - 1, -1):
            dp[s] += dp[s - num]
    return dp[subset_sum]
```

**Complexity**
- Time: O(n × S) where S = (total + target) / 2. Space: O(S).

**When to use this approach**
- Best when: optimal DP reduction.

---

### Approach 2 — Memoized DFS

**Intuition**
Recurse through each element: add or subtract it. Memoize (index, current_sum) pairs.

**Code**
```python
def findTargetSumWays(self, nums, target):
    from functools import lru_cache
    @lru_cache(maxsize=None)
    def dfs(i, total):
        if i == len(nums):
            return 1 if total == target else 0
        return dfs(i + 1, total + nums[i]) + dfs(i + 1, total - nums[i])
    return dfs(0, 0)
```

**Complexity**
- Time: O(n × S) where S = sum range. Space: O(n × S).

**When to use this approach**
- Best when: easier to reason about; top-down thinking.
- Avoid when: large sum range makes it slower than subset sum reduction.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Subset Sum DP | O(n·S) | O(S) | Optimal space |
| Memoized DFS | O(n·S) | O(n·S) | Top-down, clearer |

## Key Takeaway

The algebraic reduction P = (total + target) / 2 transforms "assign +/- signs" into "count subsets with sum P" — a classic 0/1 knapsack problem. This reduction technique is powerful: whenever you see a partition-into-two-groups problem, check if the math simplifies to a standard DP.

## Related Problems

- [Coin Change](../coin-change/) — #322
- [Combination Sum](../combination-sum/) — #39
- [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) — #416
- [Counting Bits](../counting-bits/) — #338
