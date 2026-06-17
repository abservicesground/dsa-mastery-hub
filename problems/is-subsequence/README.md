# Is Subsequence (LeetCode #392)

## Problem Statement

Given two strings s and t, return true if s is a subsequence of t. A subsequence is formed by deleting some (or no) characters from t without changing the relative order of the remaining characters.

**Constraints:**
- 0 ≤ s.length ≤ 100
- 0 ≤ t.length ≤ 10⁴
- s and t consist only of lowercase English letters

## Examples

**Example 1:**
```
Input: s = "abc", t = "ahbgdc"
Output: true
Match: a_b__c → "ahbgdc"
```

**Example 2:**
```
Input: s = "axc", t = "ahbgdc"
Output: false
```

## Solutions

### Approach 1 — Two Pointers

**Intuition**
Use a pointer for each string. Advance both when characters match; advance only the t-pointer when they don't. If we exhaust s, it's a subsequence.

**Code**
```python
def isSubsequence(self, s, t):
    i = 0
    for char in t:
        if i < len(s) and char == s[i]:
            i += 1
    return i == len(s)
```

**Complexity**
- Time: O(n) where n = len(t). Space: O(1).

**When to use this approach**
- Best when: single query — optimal and trivial.
- Avoid when: many s queries against the same t (preprocess t instead).

---

### Approach 2 — Binary Search (Follow-up: Many Queries)

**Intuition**
If checking many strings against the same t, preprocess t into a map of character → sorted list of indices. For each character in s, binary search for the next valid position in t.

**Code**
```python
def isSubsequence(self, s, t):
    from collections import defaultdict
    import bisect
    index_map = defaultdict(list)
    for i, c in enumerate(t):
        index_map[c].append(i)
    prev = -1
    for c in s:
        if c not in index_map:
            return False
        positions = index_map[c]
        idx = bisect.bisect_right(positions, prev)
        if idx == len(positions):
            return False
        prev = positions[idx]
    return True
```

**Complexity**
- Time: O(m log n) per query after O(n) preprocessing. Space: O(n).

**When to use this approach**
- Best when: multiple s strings checked against same t (amortized preprocessing).
- Avoid when: single query — two pointers is simpler.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Two Pointers | O(n) | O(1) | Single query |
| Binary Search | O(m log n) per query | O(n) | Many queries, same t |

## Key Takeaway

The two-pointer solution is one of the simplest greedy algorithms: greedily match each character of s as early as possible in t. The follow-up (many queries) transforms it into a binary search problem on preprocessed indices — a common pattern when amortizing work across queries.

## Related Problems

- [Longest Common Subsequence](../longest-common-subsequence/) — #1143
- [Longest Increasing Subsequence](../longest-increasing-subsequence/) — #300
- [Number of Matching Subsequences](https://leetcode.com/problems/number-of-matching-subsequences/) — #792
- [Minimum Window Substring](../minimum-window-substring/) — #76
