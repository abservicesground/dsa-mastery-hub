# Remove All Adjacent Duplicates In String (LeetCode #1047)

## Problem Statement

Remove all adjacent duplicate characters repeatedly until no more removals can be made.

## Examples
```
Input: "abbaca" → remove "bb" → "aaca" → remove "aa" → "ca"
Output: "ca"
```

## Solutions

### Approach 1 — Stack

**Code**
```python
def removeDuplicates(self, s):
    stack = []
    for c in s:
        if stack and stack[-1] == c:
            stack.pop()
        else:
            stack.append(c)
    return ''.join(stack)
```

**Complexity**
- Time: O(n). Space: O(n).

## Related Problems
- [Valid Parentheses](../valid-parentheses/) — #20
