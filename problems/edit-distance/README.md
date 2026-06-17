# Edit Distance (LeetCode #72)

## Problem Statement

Given two strings `word1` and `word2`, return the minimum number of operations (insert, delete, replace) required to convert word1 into word2.

**Constraints:**
- 0 ≤ word1.length, word2.length ≤ 500
- Strings consist of lowercase English letters

## Examples

**Example 1:**
```
Input: word1 = "horse", word2 = "ros"
Output: 3
horse → rorse (replace h with r) → rose (remove r) → ros (remove e)
```

**Example 2:**
```
Input: word1 = "intention", word2 = "execution"
Output: 5
```

## Solutions

### Approach 1 — Bottom-Up DP (2D)

**Intuition**
dp[i][j] = min operations to convert word1[0..i-1] to word2[0..j-1]. If characters match, dp[i][j] = dp[i-1][j-1]. Otherwise, take the minimum of insert (dp[i][j-1]+1), delete (dp[i-1][j]+1), or replace (dp[i-1][j-1]+1).

**Code**
```python
def minDistance(self, word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1): dp[i][0] = i
    for j in range(n + 1): dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]
```

**Complexity**
- Time: O(m × n). Space: O(m × n).

**When to use this approach**
- Best when: clear 2D table for understanding.

---

### Approach 2 — Space-Optimized DP

**Intuition**
Each row only depends on the previous row. Use two 1D arrays.

**Code**
```python
def minDistance(self, word1, word2):
    m, n = len(word1), len(word2)
    prev = list(range(n + 1))
    for i in range(1, m + 1):
        curr = [i] + [0] * n
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                curr[j] = prev[j-1]
            else:
                curr[j] = 1 + min(prev[j], curr[j-1], prev[j-1])
        prev = curr
    return prev[n]
```

**Complexity**
- Time: O(m × n). Space: O(n).

**When to use this approach**
- Best when: space optimization matters.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| 2D DP | O(m·n) | O(m·n) | Clear, standard |
| Space-Optimized | O(m·n) | O(n) | Memory constrained |

## Key Takeaway

Edit distance (Levenshtein distance) is the canonical 2D DP problem. The three operations (insert, delete, replace) map to three neighboring cells in the DP table. This problem teaches the general framework for string-to-string transformation DPs: compare characters, branch on match vs. mismatch.

## Related Problems

- [Longest Common Subsequence](../longest-common-subsequence/) — #1143 — Similar 2D DP
- [Longest Palindromic Substring](../longest-palindromic-substring/) — #5
- [Word Break](../word-break/) — #139
- [Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/) — #115
- [Interleaving String](https://leetcode.com/problems/interleaving-string/) — #97
