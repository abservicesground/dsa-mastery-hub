# Zigzag Conversion (LeetCode #6)

## Problem Statement

Write a string in a zigzag pattern on a given number of rows, then read line by line.

## Examples
```
Input: s = "PAYPALISHIRING", numRows = 3
P   A   H   N
A P L S I I G
Y   I   R
Output: "PAHNAPLSIIGYIR"
```

## Solutions

### Approach 1 — Row Simulation

**Code**
```python
def convert(self, s, numRows):
    if numRows == 1: return s
    rows = [''] * numRows
    row, direction = 0, 1
    for c in s:
        rows[row] += c
        if row == 0: direction = 1
        elif row == numRows - 1: direction = -1
        row += direction
    return ''.join(rows)
```

**Complexity:** Time O(n), Space O(n).

## Related Problems
- [Reverse String](../reverse-string/) — #344
