# Word Pattern (LeetCode #290)

## Problem Statement

Given a pattern and a string s, determine if s follows the same pattern. Each letter in pattern maps to exactly one word in s (bijection).

**Constraints:**
- 1 ≤ pattern.length ≤ 300
- 1 ≤ s.length ≤ 3000

## Examples

**Example 1:**
```
Input: pattern = "abba", s = "dog cat cat dog"
Output: true
```

## Solutions

### Approach 1 — Two Hash Maps (Bijection)

**Code**
```python
def wordPattern(self, pattern, s):
    words = s.split()
    if len(pattern) != len(words): return False
    p_to_w, w_to_p = {}, {}
    for p, w in zip(pattern, words):
        if p in p_to_w and p_to_w[p] != w: return False
        if w in w_to_p and w_to_p[w] != p: return False
        p_to_w[p] = w
        w_to_p[w] = p
    return True
```

**Complexity**
- Time: O(n). Space: O(n).

## Key Takeaway

Bijection (one-to-one and onto) requires two maps — one for each direction.

## Related Problems

- [Valid Anagram](../valid-anagram/) — #242
- [Ransom Note](../ransom-note/) — #383
