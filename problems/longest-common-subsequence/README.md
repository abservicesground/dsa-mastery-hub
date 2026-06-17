# Longest Common Subsequence

**LeetCode #1143** | Medium | Dynamic Programming

## Problem Statement

Given two strings `text1` and `text2`, return the length of their **longest common subsequence**. A subsequence is a sequence that can be derived from a string by deleting zero or more characters without changing the relative order of the remaining characters. If there is no common subsequence, return `0`.

**Constraints:**
- `1 <= text1.length, text2.length <= 1000`
- `text1` and `text2` consist of lowercase English letters only.

---

## Examples

### Example 1

**Input:** `text1 = "abcde"`, `text2 = "ace"`
**Output:** `3`

**Trace:**
- Compare the two strings character by character using indices `i` (into text1) and `j` (into text2).
- `text1[0] = 'a'` matches `text2[0] = 'a'`. Count it, advance both: LCS so far = `"a"`.
- `text1[1] = 'b'` does not match `text2[1] = 'c'`. We branch: skip `'b'` in text1.
- `text1[2] = 'c'` matches `text2[1] = 'c'`. Count it, advance both: LCS so far = `"ac"`.
- `text1[3] = 'd'` does not match `text2[2] = 'e'`. Skip `'d'` in text1.
- `text1[4] = 'e'` matches `text2[2] = 'e'`. Count it, advance both: LCS so far = `"ace"`.
- The longest common subsequence is `"ace"` with length 3.

### Example 2

**Input:** `text1 = "abc"`, `text2 = "abc"`
**Output:** `3`

**Trace:**
- Every character matches in order: `'a'` matches `'a'`, `'b'` matches `'b'`, `'c'` matches `'c'`.
- The entire string is a common subsequence: `"abc"` with length 3.

### Example 3

**Input:** `text1 = "abc"`, `text2 = "def"`
**Output:** `0`

**Trace:**
- No character in text1 appears in text2.
- There is no common subsequence, so the answer is 0.

---

## Solutions

### Approach 1 — Top-Down Memoization

**Intuition**

We can define a recursive function `dp(i, j)` that returns the LCS length for `text1[i:]` and `text2[j:]`. At each call, if the characters at positions `i` and `j` match, they must be part of the LCS (we add 1 and advance both pointers). If they don't match, we have two choices: skip the character in text1 or skip the character in text2, and we take the better result. Without memoization this would explore an exponential number of paths, but since there are only `m * n` distinct `(i, j)` states, caching makes each state O(1) to revisit.

**Algorithm**

1. Define a recursive function `dp(i, j)` with memoization:
   - If `i == len(text1)` or `j == len(text2)`, return 0 (one string is exhausted).
   - If `text1[i] == text2[j]`, return `1 + dp(i + 1, j + 1)` (match found, advance both).
   - Otherwise, return `max(dp(i + 1, j), dp(i, j + 1))` (skip one character from either string).
2. Call `dp(0, 0)`.

**Code**

```python
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        from functools import lru_cache

        @lru_cache(maxsize=None)
        def dp(i, j):
            if i == len(text1) or j == len(text2):
                return 0
            if text1[i] == text2[j]:
                return 1 + dp(i + 1, j + 1)
            return max(dp(i + 1, j), dp(i, j + 1))

        return dp(0, 0)
```

**Complexity**

- **Time: O(m * n)** — There are `m * n` unique `(i, j)` states, each computed in O(1).
- **Space: O(m * n)** — The memoization cache stores up to `m * n` entries, plus recursion stack depth up to `m + n`.

**When to use this approach**

- **Best when:** The recursive structure is intuitive, or when only a subset of the `m * n` states are actually reachable (e.g., very different string lengths).
- **Avoid when:** Stack depth is a concern. With both strings up to length 1000, the recursion depth can reach 2000, requiring `sys.setrecursionlimit` adjustments in Python.

---

### Approach 2 — Bottom-Up Tabulation

**Intuition**

Instead of recursing from the start of both strings, build a 2D table `dp` where `dp[i][j]` represents the LCS length of `text1[:i]` and `text2[:j]`. We fill the table row by row. When characters match (`text1[i-1] == text2[j-1]`), the LCS grows by 1 from the diagonal: `dp[i][j] = dp[i-1][j-1] + 1`. When they don't match, we carry forward the best result from either dropping a character from text1 or text2: `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`. This eliminates recursion and fills the entire table in a clean double loop.

**Algorithm**

1. Create a 2D array `dp` of size `(m + 1) x (n + 1)`, initialized to 0. Row 0 and column 0 represent empty string cases.
2. For each `i` from 1 to `m` and each `j` from 1 to `n`:
   - If `text1[i - 1] == text2[j - 1]`, set `dp[i][j] = dp[i - 1][j - 1] + 1`.
   - Otherwise, set `dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])`.
3. Return `dp[m][n]`.

**Code**

```python
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

        return dp[m][n]
```

**Complexity**

- **Time: O(m * n)** — Two nested loops, each iterating over the length of one string.
- **Space: O(m * n)** — The 2D `dp` table has `(m + 1) * (n + 1)` cells.

**When to use this approach**

- **Best when:** You want clean iterative code with no recursion overhead, or you need to reconstruct the actual LCS by backtracking through the table.
- **Avoid when:** Memory is extremely constrained and both strings are very long. In that case, space can be optimized to O(min(m, n)) by keeping only two rows at a time, though this sacrifices the ability to reconstruct the subsequence.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Top-Down Memoization | O(m * n) | O(m * n) | Recursive thinking, potentially sparse state space |
| Bottom-Up Tabulation | O(m * n) | O(m * n) | Optimal iterative solution, LCS reconstruction, interview default |

---

## Key Takeaway

Longest Common Subsequence is the foundational **2D dynamic programming problem on string pairs**. The core idea is to define a state over two indices `(i, j)` -- one per string -- and at each state either match the current characters (moving both indices forward) or skip a character from one string. This two-index, match-or-skip framework is the template for a wide family of string DP problems: edit distance, shortest common supersequence, interleaving strings, and more. Whenever you see a problem asking you to compare, align, or transform two sequences, reach for an `m x n` DP table with the diagonal-or-max recurrence.

---

## Related Problems

- **[72. Edit Distance](https://leetcode.com/problems/edit-distance/)** — Same 2D string-pair DP structure, but the operations are insert, delete, and replace instead of just matching.
- **[583. Delete Operation for Two Strings](https://leetcode.com/problems/delete-operation-for-two-strings/)** — Minimum deletions to make two strings equal; directly solvable via LCS (answer = `m + n - 2 * LCS`).
- **[1092. Shortest Common Supersequence](https://leetcode.com/problems/shortest-common-supersequence/)** — Build the shortest string containing both inputs as subsequences; requires LCS table backtracking.
- **[516. Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence/)** — LCS of a string with its reverse; reduces directly to this problem.
- **[718. Maximum Length of Repeated Subarray](https://leetcode.com/problems/maximum-length-of-repeated-subarray/)** — Similar 2D table but for contiguous subarrays instead of subsequences.
