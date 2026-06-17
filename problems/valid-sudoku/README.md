# Valid Sudoku (LeetCode #36)

## Problem Statement

Determine if a 9x9 Sudoku board is valid. Only the filled cells need to be validated according to the rules: each row, column, and 3x3 sub-box must contain digits 1-9 without repetition.

**Constraints:**
- board.length == 9, board[i].length == 9
- board[i][j] is a digit 1-9 or '.'

## Examples

**Example 1:**
```
Input: A partially filled valid Sudoku board
Output: true
```

## Solutions

### Approach 1 — Hash Sets

**Intuition**
Use sets to track seen numbers for each row, column, and 3x3 box. For each filled cell, check if the number already exists in any of its three sets.

**Code**
```python
def isValidSudoku(self, board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    for r in range(9):
        for c in range(9):
            num = board[r][c]
            if num == '.': continue
            box_idx = (r // 3) * 3 + c // 3
            if num in rows[r] or num in cols[c] or num in boxes[box_idx]:
                return False
            rows[r].add(num)
            cols[c].add(num)
            boxes[box_idx].add(num)
    return True
```

**Complexity**
- Time: O(1) — fixed 81 cells. Space: O(1) — fixed size sets.

**When to use this approach**
- Best when: always — clean and efficient.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Hash Sets | O(1) | O(1) | Only approach needed |

## Key Takeaway

The box index formula `(row // 3) * 3 + col // 3` maps each cell to one of 9 boxes (0-8). This is a useful pattern for any grid problem that needs sub-grid identification.

## Related Problems

- [Spiral Matrix](../spiral-matrix/) — #54 — Grid traversal
- [Set Matrix Zeroes](../set-matrix-zeroes/) — #73
- [Rotate Image](../rotate-image/) — #48
