# Triangle (LeetCode #120)

## Problem Statement

Given a triangle array, find the minimum path sum from top to bottom. Each step move to adjacent numbers on the row below.

## Solutions

### Approach 1 — Bottom-Up DP

**Code**
```python
def minimumTotal(self, triangle):
    dp = triangle[-1][:]
    for i in range(len(triangle) - 2, -1, -1):
        for j in range(len(triangle[i])):
            dp[j] = triangle[i][j] + min(dp[j], dp[j+1])
    return dp[0]
```

**Complexity:** Time O(n²), Space O(n).

## Related Problems
- [Minimum Path Sum](../minimum-path-sum/) — #64
- [Unique Paths](../unique-paths/) — #62
