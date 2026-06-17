# N-Queens (LeetCode #51)

## Problem Statement

Place n queens on an n×n chessboard so that no two queens attack each other. Return all distinct solutions, each as a board configuration.

**Constraints:**
- 1 ≤ n ≤ 9

## Examples

**Example 1:**
```
Input: n = 4
Output: [[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
```

## Solutions

### Approach 1 — Backtracking

**Intuition**
Place queens row by row. Track occupied columns, diagonals (row-col), and anti-diagonals (row+col). At each row, try each column; if safe, place and recurse.

**Code**
```python
def solveNQueens(self, n):
    result = []
    cols = set()
    diag = set()      # row - col
    anti_diag = set()  # row + col
    board = [['.' ] * n for _ in range(n)]

    def backtrack(row):
        if row == n:
            result.append([''.join(r) for r in board])
            return
        for col in range(n):
            if col in cols or (row - col) in diag or (row + col) in anti_diag:
                continue
            cols.add(col)
            diag.add(row - col)
            anti_diag.add(row + col)
            board[row][col] = 'Q'
            backtrack(row + 1)
            board[row][col] = '.'
            cols.remove(col)
            diag.remove(row - col)
            anti_diag.remove(row + col)

    backtrack(0)
    return result
```

**Complexity**
- Time: O(n!). Space: O(n²).

**When to use this approach**
- Best when: always — classic backtracking.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Backtracking | O(n!) | O(n²) | Only approach needed |

## Key Takeaway

The key optimization is tracking conflicts with sets for columns, diagonals (row-col constant), and anti-diagonals (row+col constant). This gives O(1) conflict checking instead of O(n). N-Queens is the canonical backtracking problem — the same framework applies to Sudoku solver, combination generation, etc.

## Related Problems

- [Permutations](../permutations/) — #46 — Backtracking
- [Combination Sum](../combination-sum/) — #39
- [Word Search](../word-search/) — #79
