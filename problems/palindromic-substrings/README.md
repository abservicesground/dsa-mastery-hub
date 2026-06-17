# Palindromic Substrings (LeetCode #647)

## Problem Statement

Given a string `s`, return the number of palindromic substrings in it. A substring is a contiguous sequence of characters. A string is a palindrome when it reads the same backward as forward.

**Constraints:**
- 1 ≤ s.length ≤ 1000
- `s` consists of lowercase English letters

## Examples

**Example 1:**
```
Input: s = "abc"
Output: 3

Palindromes: "a", "b", "c". No multi-character palindromes.
```

**Example 2:**
```
Input: s = "aaa"
Output: 6

Palindromes: "a"(×3), "aa"(×2), "aaa"(×1) = 3 + 2 + 1 = 6.
```

## Solutions

### Approach 1 — Expand Around Center

**Intuition**
Every palindrome has a center. Iterate over all 2n−1 centers (n single-character centers for odd-length, n−1 gap centers for even-length). From each center, expand outward while characters match, counting each expansion as a new palindrome.

**Algorithm**
1. For each index i, expand from (i, i) counting odd-length palindromes.
2. For each index i, expand from (i, i+1) counting even-length palindromes.
3. Sum all counts.

**Code**
```python
def countSubstrings(self, s: str) -> int:
    count = 0
    for i in range(len(s)):
        for left, right in [(i, i), (i, i + 1)]:
            while left >= 0 and right < len(s) and s[left] == s[right]:
                count += 1
                left -= 1
                right += 1
    return count
```

**Complexity**
- Time: O(n²) — n centers, each expansion is O(n) worst case.
- Space: O(1) — only pointer variables.

**When to use this approach**
- Best when: interview default. Simple, O(1) space, and fast enough for n ≤ 1000.
- Avoid when: you need O(n) for very large strings.

---

### Approach 2 — Dynamic Programming

**Intuition**
`dp[i][j] = True` if `s[i..j]` is a palindrome. Base cases: single characters and matching pairs. Transition: `dp[i][j] = (s[i] == s[j]) and dp[i+1][j-1]`. Count all True entries.

**Algorithm**
1. Mark all single characters as palindromes.
2. Check all pairs.
3. For lengths 3 to n, use the DP transition.
4. Count all True cells.

**Code**
```python
def countSubstrings(self, s: str) -> int:
    n = len(s)
    dp = [[False] * n for _ in range(n)]
    count = 0
    for i in range(n):
        dp[i][i] = True
        count += 1
    for i in range(n - 1):
        if s[i] == s[i + 1]:
            dp[i][i + 1] = True
            count += 1
    for length in range(3, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j] and dp[i + 1][j - 1]:
                dp[i][j] = True
                count += 1
    return count
```

**Complexity**
- Time: O(n²).
- Space: O(n²) for the DP table.

**When to use this approach**
- Best when: you need the full palindrome table for a follow-up (like Palindrome Partitioning).
- Avoid when: you only need the count — expand-around-center uses O(1) space.

---

### Approach 3 — Manacher's Algorithm

**Intuition**
Manacher's computes the longest palindrome radius at every center in O(n) by exploiting symmetry of already-found palindromes. The total count of palindromic substrings can be derived from these radii.

**Algorithm**
1. Transform string with separators to handle even-length uniformly.
2. Run Manacher's to get palindrome radius at each position.
3. Convert radii to palindrome counts.

**Code**
```python
def countSubstrings(self, s: str) -> int:
    t = '^#' + '#'.join(s) + '#$'
    n = len(t)
    radii = [0] * n
    center = right = 0
    for i in range(1, n - 1):
        mirror = 2 * center - i
        if i < right:
            radii[i] = min(right - i, radii[mirror])
        while t[i + radii[i] + 1] == t[i - radii[i] - 1]:
            radii[i] += 1
        if i + radii[i] > right:
            center, right = i, i + radii[i]
    count = 0
    for i in range(1, n - 1):
        count += (radii[i] + 1) // 2 if t[i] != '#' else radii[i] // 2
    return count
```

**Complexity**
- Time: O(n).
- Space: O(n).

**When to use this approach**
- Best when: n is very large and O(n²) is too slow.
- Avoid when: in interviews — expand-around-center is expected and sufficient.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Expand Around Center | O(n²) | O(1) | Interview standard |
| DP | O(n²) | O(n²) | Need full palindrome table |
| Manacher's | O(n) | O(n) | Large inputs, competitive programming |

## Key Takeaway

Counting palindromic substrings is a variation of "Longest Palindromic Substring" — same techniques, different aggregation. Expand-around-center naturally counts every palindrome it encounters during expansion. The DP table precomputes all palindromic substrings, useful when multiple queries will be made against the same string (like in Palindrome Partitioning).

## Related Problems

- [Longest Palindromic Substring](../longest-palindromic-substring/) — #5 — Same techniques, find longest instead of count
- [Valid Palindrome](../valid-palindrome/) — #125 — Basic palindrome check
- [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) — #131 — Uses palindrome precomputation
- [Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence/) — #516
- [Count Different Palindromic Subsequences](https://leetcode.com/problems/count-different-palindromic-subsequences/) — #730
