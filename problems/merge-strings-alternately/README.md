# Merge Strings Alternately (LeetCode #1768)

## Problem Statement

Given two strings `word1` and `word2`, merge them by adding letters in alternating order, starting with word1. If one string is longer, append the remaining letters at the end.

**Constraints:**
- 1 ≤ word1.length, word2.length ≤ 100
- word1 and word2 consist of lowercase English letters

## Examples

**Example 1:**
```
Input: word1 = "abc", word2 = "pqr"
Output: "apbqcr"
```

**Example 2:**
```
Input: word1 = "ab", word2 = "pqrs"
Output: "apbqrs"
```

## Solutions

### Approach 1 — Two Pointers

**Intuition**
Iterate through both strings simultaneously, alternating characters. Append remaining characters from the longer string.

**Code**
```python
def mergeAlternately(self, word1, word2):
    result = []
    i = 0
    while i < len(word1) or i < len(word2):
        if i < len(word1): result.append(word1[i])
        if i < len(word2): result.append(word2[i])
        i += 1
    return ''.join(result)
```

**Complexity**
- Time: O(m + n). Space: O(m + n).

**When to use this approach**
- Best when: clear and straightforward.

---

### Approach 2 — zip_longest

**Intuition**
Use itertools.zip_longest to pair characters, filling with empty string for the shorter one.

**Code**
```python
def mergeAlternately(self, word1, word2):
    from itertools import zip_longest
    return ''.join(a + b for a, b in zip_longest(word1, word2, fillvalue=''))
```

**Complexity**
- Time: O(m + n). Space: O(m + n).

**When to use this approach**
- Best when: Pythonic one-liner.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Two Pointers | O(m+n) | O(m+n) | Clear logic |
| zip_longest | O(m+n) | O(m+n) | Pythonic |

## Key Takeaway

Simple interleaving problems like this test basic iteration and string building. The two-pointer approach generalizes to any merging of sequences, while zip_longest is a Python-specific tool worth knowing.

## Related Problems

- [Merge Sorted Array](../merge-sorted-array/) — #88
- [Merge Two Sorted Lists](../merge-two-sorted-lists/) — #21
- [Add Binary](../add-binary/) — #67
