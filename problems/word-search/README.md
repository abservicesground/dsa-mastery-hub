# 79. Word Search

> Original baseline solution credit: Gregory Hogg (@gahogg) https://github.com/gahogg/Leetcode-Solutions

## Problem Statement

Given an `m x n` grid of characters `board` and a string `word`, return `true` if `word` exists in the grid. The word can be constructed from letters of sequentially adjacent cells (horizontally or vertically neighboring). The same cell may not be used more than once in a single word path.

### Constraints

- `m == board.length`
- `n == board[i].length`
- `1 <= m, n <= 6`
- `1 <= word.length <= 15`
- `board` and `word` consist of only lowercase English letters.

## Examples

### Example 1

```
Input: board = [["A","B","C","E"],
                ["S","F","C","S"],
                ["A","D","E","E"]], word = "ABCCED"
Output: true
```

```
[A] [B] [C]  E
 S   F  [C]  S
 A  [D] [E]  E
```

### Example 2

```
Input: board = [["A","B","C","E"],
                ["S","F","C","S"],
                ["A","D","E","E"]], word = "SEE"
Output: true
```

```
 A   B   C   E
 S   F   C  [S]
 A   D  [E] [E]
```

### Example 3

```
Input: board = [["A","B","C","E"],
                ["S","F","C","S"],
                ["A","D","E","E"]], word = "ABCB"
Output: false
```

No valid path exists because the same cell cannot be reused.

## Solutions

### Solution 1: Basic Backtracking with Board Marking

#### Intuition

Start a depth-first search from every cell that matches the first character. At each step, mark the current cell as visited (by replacing its value with `#`), explore all four neighbors for the next character, then restore the cell. If we match all characters, the word exists.

#### Algorithm

1. For each cell `(r, c)` in the board:
   - If `board[r][c] == word[0]`, launch DFS from `(r, c)` with index `0`.
2. DFS(`r, c, idx`):
   - If `idx == len(word)`, return `True` (all characters matched).
   - If out of bounds, or `board[r][c] != word[idx]`, return `False`.
   - Save `board[r][c]`, replace it with `#` to mark as visited.
   - Recurse into all four neighbors with `idx + 1`.
   - Restore `board[r][c]` (backtrack).
   - Return whether any neighbor succeeded.
3. Return `True` if any starting cell succeeds, else `False`.

#### Complexity

- **Time:** O(m * n * 4^L) where L is the word length. Each cell can start a search, and from each position we branch into at most 4 directions, up to L levels deep.
- **Space:** O(L) for the recursion stack (the board is modified in place, no extra visited set needed).

#### When to Use

The standard approach for grid-based word search. Simple, correct, and sufficient for the given constraints (small board, short word).

---

### Solution 2: Optimized Backtracking with Early Termination

#### Intuition

Before running any DFS, perform a quick frequency check: count each character in the board and in the word. If any character in the word appears more often than it does on the board, the answer is immediately `False`. Additionally, if the last character of the word is more common on the board than the first, reverse the word before searching -- this creates more aggressive pruning by starting from the rarer character.

#### Algorithm

1. Count character frequencies on the board and in the word.
2. If any character in the word has a higher count than on the board, return `False`.
3. If `board_count[word[-1]] > board_count[word[0]]`, reverse the word (search from the rarer end).
4. Run the same backtracking DFS as Solution 1.

#### Complexity

- **Time:** O(m * n * 4^L) worst case, but the frequency pre-check and word reversal can prune entire searches before they start, dramatically reducing the average case.
- **Space:** O(L) for the recursion stack, plus O(1) for the frequency counter (at most 26 entries).

#### When to Use

When the board is dense with repeated characters or the word contains characters rare on the board. The frequency pre-check is cheap (linear scan) and can short-circuit impossible cases instantly. The word-reversal trick reduces branching by starting DFS from whichever end of the word has fewer matching cells on the board.

## Comparison Table

| Aspect | Basic Backtracking | Optimized with Frequency Check |
|---|---|---|
| Time Complexity | O(m * n * 4^L) | O(m * n * 4^L) worst case |
| Space Complexity | O(L) | O(L) |
| Pre-processing | None | Character frequency comparison |
| Pruning Power | None before DFS | Can reject impossible cases in O(m*n) |
| Word Reversal | No | Yes, starts from rarer character end |
| Code Complexity | Minimal | Slightly more setup |
| Best For | Small inputs, simple implementation | Larger inputs, repeated characters |

## Key Takeaway

Backtracking on grids follows a consistent pattern: (1) choose a starting cell, (2) explore neighbors recursively while marking visited cells, (3) undo the marking when backtracking. The in-place marking trick (replacing a cell with `#`) avoids the overhead of a separate visited set. The real art is in pruning: a simple frequency check before any DFS can eliminate impossible cases instantly, and searching from the rarer end of the word reduces the branching factor at the root of the search tree, where pruning has the largest impact.

## Related Problems

- [212. Word Search II](https://leetcode.com/problems/word-search-ii/) -- Search for multiple words simultaneously using a Trie + backtracking.
- [980. Unique Paths III](https://leetcode.com/problems/unique-paths-iii/) -- Backtracking on a grid with visit-all-cells constraint.
- [37. Sudoku Solver](https://leetcode.com/problems/sudoku-solver/) -- Classic constraint-based backtracking on a grid.
- [51. N-Queens](https://leetcode.com/problems/n-queens/) -- Backtracking with pruning on a board structure.
