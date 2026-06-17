# Longest Palindromic Substring (LeetCode #5)

## Problem Statement

Given a string `s`, return the longest palindromic substring in `s`.

**Constraints:**
- 1 ≤ s.length ≤ 1000
- `s` consists of only digits and English letters

## Examples

**Example 1:**
```
Input: s = "babad"
Output: "bab" (or "aba" — both valid)

"bab": expand from center 'a' at index 1 → b-a-b ✓
"aba": expand from center 'b' at index 2 → a-b-a ✓
```

**Example 2:**
```
Input: s = "cbbd"
Output: "bb"

Even-length palindrome centered between index 1 and 2.
```

**Example 3:**
```
Input: s = "a"
Output: "a"
```

## Solutions

### Approach 1 — Expand Around Center

**Intuition**
Every palindrome has a center. For odd-length palindromes, the center is a single character; for even-length, the center is between two characters. Iterate over all 2n−1 possible centers and expand outward while characters match. Track the longest one found.

**Algorithm**
1. For each index i, expand around center (i, i) for odd-length palindromes.
2. For each index i, expand around center (i, i+1) for even-length palindromes.
3. Track the longest palindrome found across all expansions.

**Code**
```python
def longestPalindrome(self, s: str) -> str:
    def expand(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1:right]

    result = ""
    for i in range(len(s)):
        odd = expand(i, i)
        even = expand(i, i + 1)
        result = max(result, odd, even, key=len)
    return result
```

**Complexity**
- Time: O(n²) — n centers, each expansion is O(n) worst case.
- Space: O(1) — only pointer variables (ignoring output string).

**When to use this approach**
- Best when: you want the interview sweet spot — O(n²) time with O(1) space, easy to implement and explain.
- Avoid when: n is very large and O(n) is required (rare in interviews).

---

### Approach 2 — Dynamic Programming

**Intuition**
Build a 2D table where `dp[i][j]` is True if `s[i..j]` is a palindrome. Base cases: single characters and matching pairs. Transition: `dp[i][j] = (s[i] == s[j]) and dp[i+1][j-1]`. Fill by increasing substring length.

**Algorithm**
1. Initialize dp[i][i] = True for all i.
2. Check pairs: dp[i][i+1] = (s[i] == s[i+1]).
3. For lengths 3 to n: dp[i][j] = s[i] == s[j] and dp[i+1][j-1].
4. Track the longest palindrome found.

**Code**
```python
def longestPalindrome(self, s: str) -> str:
    n = len(s)
    dp = [[False] * n for _ in range(n)]
    start, max_len = 0, 1

    for i in range(n):
        dp[i][i] = True

    for i in range(n - 1):
        if s[i] == s[i + 1]:
            dp[i][i + 1] = True
            start, max_len = i, 2

    for length in range(3, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j] and dp[i + 1][j - 1]:
                dp[i][j] = True
                if length > max_len:
                    start, max_len = i, length

    return s[start:start + max_len]
```

**Complexity**
- Time: O(n²) — fill n² entries.
- Space: O(n²) — the DP table.

**When to use this approach**
- Best when: you need all palindromic substrings (not just the longest) for a follow-up problem like Palindrome Partitioning.
- Avoid when: you only need the longest — expand-around-center uses O(1) space for the same time complexity.

---

### Approach 3 — Manacher's Algorithm

**Intuition**
Exploits symmetry: if you've found a large palindrome, positions within it can reuse the palindrome radii of their mirror positions. By maintaining a rightmost boundary and its center, most positions get their radius in O(1), achieving O(n) total.

**Algorithm**
1. Transform string to handle even-length: insert '#' between characters and sentinels at ends.
2. For each position, start with the mirror's radius (capped by the boundary).
3. Expand further if possible.
4. Update center and boundary when the palindrome extends past the current boundary.
5. Find the maximum radius and extract the original substring.

**Code**
```python
def longestPalindrome(self, s: str) -> str:
    transformed = '^#' + '#'.join(s) + '#$'
    n = len(transformed)
    radii = [0] * n
    center = right = 0

    for i in range(1, n - 1):
        mirror = 2 * center - i
        if i < right:
            radii[i] = min(right - i, radii[mirror])
        while transformed[i + radii[i] + 1] == transformed[i - radii[i] - 1]:
            radii[i] += 1
        if i + radii[i] > right:
            center, right = i, i + radii[i]

    max_radius = max(radii)
    max_center = radii.index(max_radius)
    start = (max_center - max_radius) // 2
    return s[start:start + max_radius]
```

**Complexity**
- Time: O(n) — each position is expanded at most once due to the boundary tracking.
- Space: O(n) — the radii array and transformed string.

**When to use this approach**
- Best when: O(n) is required and you want to demonstrate advanced algorithm knowledge.
- Avoid when: interviews rarely expect Manacher's — expand-around-center is sufficient.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Expand Around Center | O(n²) | O(1) | Interview default, simple and efficient |
| Dynamic Programming | O(n²) | O(n²) | When you need all palindromic substrings |
| Manacher's | O(n) | O(n) | Optimal time, competitive programming |

## Key Takeaway

Expand-around-center is the go-to for palindrome substring problems in interviews. It naturally handles both odd and even lengths, uses O(1) space, and is easy to code correctly. Manacher's is the theoretically optimal O(n) solution but is rarely expected — know it exists, but lead with expand-around-center.

## Related Problems

- [Valid Palindrome](../valid-palindrome/) — #125 — Basic palindrome check
- [Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) — #647 — Count all palindromic substrings
- [Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence/) — #516 — DP on subsequences
- [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) — #131 — Uses palindrome precomputation
- [Shortest Palindrome](https://leetcode.com/problems/shortest-palindrome/) — #214
