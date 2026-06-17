# Reverse Words in a String (LeetCode #151)

## Problem Statement

Reverse the order of words in a string. Words are separated by spaces. Remove leading/trailing/extra spaces.

## Examples
```
Input: "  hello world  "
Output: "world hello"
```

## Solutions

### Approach 1 — Split and Reverse

**Code**
```python
def reverseWords(self, s):
    return ' '.join(s.split()[::-1])
```

**Complexity:** Time O(n), Space O(n).

## Related Problems
- [Reverse String](../reverse-string/) — #344
