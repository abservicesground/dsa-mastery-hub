# Interleaving String (LeetCode #97)

## Problem Statement

Given strings `s1`, `s2`, and `s3`, determine whether s3 is formed by interleaving s1 and s2. s3 is an interleaving of s1 and s2 if it contains all characters of s1 and s2 with the relative order of characters in each string preserved.

**Constraints:**
- 0 ≤ s1.length, s2.length ≤ 100
- 0 ≤ s3.length ≤ 200
- All strings consist of lowercase English letters

## Examples

**Example 1:**
```
Input: s1 = "aabcc", s2 = "dbbca", s3 = "aadbbcbcac"
Output: true
```

## Solutions

### Approach 1 — Bottom-Up DP (2D)

**Intuition**
dp[i][j] = true if s3[0..i+j-1] can be formed by interleaving s1[0..i-1] and s2[0..j-1]. At each step, the next character of s3 must come from either s1 or s2.

**Code**
```python
def isInterleave(self, s1, s2, s3):
    m, n = len(s1), len(s2)
    if m + n != len(s3): return False
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    for i in range(1, m + 1):
        dp[i][0] = dp[i-1][0] and s1[i-1] == s3[i-1]
    for j in range(1, n + 1):
        dp[0][j] = dp[0][j-1] and s2[j-1] == s3[j-1]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = ((dp[i-1][j] and s1[i-1] == s3[i+j-1]) or
                        (dp[i][j-1] and s2[j-1] == s3[i+j-1]))
    return dp[m][n]
```

**Complexity**
- Time: O(m × n). Space: O(m × n), optimizable to O(n).

**When to use this approach**
- Best when: standard 2D DP approach, clear transitions.

---

### Approach 2 — Space-Optimized DP

**Code**
```python
def isInterleave(self, s1, s2, s3):
    m, n = len(s1), len(s2)
    if m + n != len(s3): return False
    dp = [False] * (n + 1)
    for i in range(m + 1):
        for j in range(n + 1):
            if i == 0 and j == 0:
                dp[j] = True
            elif i == 0:
                dp[j] = dp[j-1] and s2[j-1] == s3[j-1]
            elif j == 0:
                dp[j] = dp[j] and s1[i-1] == s3[i-1]
            else:
                dp[j] = ((dp[j] and s1[i-1] == s3[i+j-1]) or
                         (dp[j-1] and s2[j-1] == s3[i+j-1]))
    return dp[n]
```

**Complexity**
- Time: O(m × n). Space: O(n).

**When to use this approach**
- Best when: space matters.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| 2D DP | O(m·n) | O(m·n) | Clear |
| 1D DP | O(m·n) | O(n) | Space-efficient |

## Key Takeaway

Interleaving String is a 2D DP where the state (i, j) represents how many characters we've consumed from s1 and s2. The key constraint is i + j characters of s3 must be consumed in total, so the s3 index is determined by i + j. This makes the DP well-defined without a third dimension.

## Related Problems

- [Edit Distance](../edit-distance/) — #72 — 2D string DP
- [Longest Common Subsequence](../longest-common-subsequence/) — #1143
- [Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/) — #115
- [Word Break](../word-break/) — #139
