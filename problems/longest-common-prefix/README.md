# Longest Common Prefix (LeetCode #14)

## Problem Statement

Write a function to find the longest common prefix string amongst an array of strings. If there is no common prefix, return "".

**Constraints:**
- 1 ≤ strs.length ≤ 200
- 0 ≤ strs[i].length ≤ 200
- strs[i] consists of lowercase English letters only

## Examples

**Example 1:**
```
Input: strs = ["flower","flow","flight"]
Output: "fl"
```

**Example 2:**
```
Input: strs = ["dog","racecar","car"]
Output: ""
```

## Solutions

### Approach 1 — Vertical Scanning

**Intuition**
Compare characters at the same position across all strings. Stop when a mismatch is found or any string ends.

**Code**
```python
def longestCommonPrefix(self, strs):
    if not strs: return ""
    for i in range(len(strs[0])):
        char = strs[0][i]
        for s in strs[1:]:
            if i >= len(s) or s[i] != char:
                return strs[0][:i]
    return strs[0]
```

**Complexity**
- Time: O(S) where S is sum of all characters (at most). Space: O(1).

**When to use this approach**
- Best when: simple, efficient, early termination on short common prefixes.

---

### Approach 2 — Sort and Compare Extremes

**Intuition**
After sorting lexicographically, the first and last strings are the most different. The common prefix of just these two is the answer for the entire array.

**Code**
```python
def longestCommonPrefix(self, strs):
    if not strs: return ""
    strs.sort()
    first, last = strs[0], strs[-1]
    i = 0
    while i < len(first) and i < len(last) and first[i] == last[i]:
        i += 1
    return first[:i]
```

**Complexity**
- Time: O(S log n) for sort + O(min_len) comparison. Space: O(1) extra.

**When to use this approach**
- Best when: elegant trick, very clean code.
- Avoid when: O(S) vertical scan is already optimal.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Vertical Scanning | O(S) | O(1) | Optimal, early exit |
| Sort + Compare | O(S log n) | O(1) | Clean code |

## Key Takeaway

Vertical scanning with early termination is ideal — it does the minimum work necessary. The sorting trick (only compare the lexicographic extremes) is a clever observation: if the first and last sorted strings share a prefix, all strings in between must too.

## Related Problems

- [Implement Trie](../implement-trie/) — #208 — Prefix-based structure
- [Word Search II](../word-search-ii/) — #212 — Trie for prefix matching
- [Longest Common Subsequence](../longest-common-subsequence/) — #1143
