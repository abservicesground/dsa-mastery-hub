# Decode String (LeetCode #394)

## Problem Statement

Given an encoded string like "3[a2[c]]", decode it. The rule is k[encoded_string] means the encoded_string is repeated k times.

**Constraints:**
- 1 ≤ s.length ≤ 30
- Input is always valid

## Examples

**Example 1:**
```
Input: "3[a2[c]]"
Output: "accaccacc"
Inner: 2[c] = "cc" → a + "cc" = "acc" → 3× = "accaccacc"
```

## Solutions

### Approach 1 — Stack

**Intuition**
Use two stacks (or one with tuples): one for the current string, one for the repeat count. On '[', push current state. On ']', pop and repeat.

**Code**
```python
def decodeString(self, s):
    stack = []
    curr_str = ""
    curr_num = 0
    for c in s:
        if c.isdigit():
            curr_num = curr_num * 10 + int(c)
        elif c == '[':
            stack.append((curr_str, curr_num))
            curr_str = ""
            curr_num = 0
        elif c == ']':
            prev_str, num = stack.pop()
            curr_str = prev_str + curr_str * num
        else:
            curr_str += c
    return curr_str
```

**Complexity**
- Time: O(output length). Space: O(output length).

## Key Takeaway

The stack saves the "context" before each '['. When we hit ']', we restore the context and append the repeated inner string. This is the standard pattern for nested bracket parsing.

## Related Problems

- [Valid Parentheses](../valid-parentheses/) — #20
- [Generate Parentheses](../generate-parentheses/) — #22
