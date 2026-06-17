# Isomorphic Strings (LeetCode #205)

## Problem Statement

Given two strings s and t, determine if they are isomorphic (characters in s can be replaced to get t, preserving order and bijection).

## Examples

**Example 1:**
```
Input: s = "egg", t = "add"
Output: true (e→a, g→d)
```

## Solutions

### Approach 1 — Two Hash Maps

**Code**
```python
def isIsomorphic(self, s, t):
    if len(s) != len(t): return False
    s_to_t, t_to_s = {}, {}
    for a, b in zip(s, t):
        if a in s_to_t and s_to_t[a] != b: return False
        if b in t_to_s and t_to_s[b] != a: return False
        s_to_t[a] = b
        t_to_s[b] = a
    return True
```

**Complexity**
- Time: O(n). Space: O(1) — at most 256 ASCII characters.

## Key Takeaway

Same bijection pattern as Word Pattern. Two maps enforce the one-to-one mapping in both directions.

## Related Problems

- [Word Pattern](../word-pattern/) — #290
- [Valid Anagram](../valid-anagram/) — #242
