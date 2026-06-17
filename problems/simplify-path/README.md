# Simplify Path (LeetCode #71)

## Problem Statement

Given a Unix-style absolute path, simplify it to the canonical form.

## Examples
```
Input: "/a/./b/../../c/"
Output: "/c"
```

## Solutions

### Approach 1 — Stack

**Code**
```python
def simplifyPath(self, path):
    stack = []
    for part in path.split('/'):
        if part == '..':
            if stack: stack.pop()
        elif part and part != '.':
            stack.append(part)
    return '/' + '/'.join(stack)
```

**Complexity**
- Time: O(n). Space: O(n).

## Related Problems
- [Valid Parentheses](../valid-parentheses/) — #20
