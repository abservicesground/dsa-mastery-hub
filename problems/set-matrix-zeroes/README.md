# Set Matrix Zeroes

**LeetCode #73** | Medium | Array, Hash Table, Matrix

## Problem Statement

Given an `m x n` integer matrix, if an element is `0`, set its entire row and entire column to `0`. You must do it **in-place** (modify the matrix directly rather than returning a new one).

**Constraints:**
- `m == matrix.length`
- `n == matrix[0].length`
- `1 <= m, n <= 200`
- `-2^31 <= matrix[i][j] <= 2^31 - 1`

**Follow-up:** Can you solve it using O(1) extra space?

---

## Examples

### Example 1

**Input:**
```
matrix = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]
```

**Output:**
```
[
    [1, 0, 1],
    [0, 0, 0],
    [1, 0, 1]
]
```

**Explanation:** The element at position (1, 1) is 0. Its entire row (row 1) and entire column (column 1) are set to 0.

### Example 2

**Input:**
```
matrix = [
    [0, 1, 2, 0],
    [3, 4, 5, 2],
    [1, 3, 1, 5]
]
```

**Output:**
```
[
    [0, 0, 0, 0],
    [0, 4, 5, 0],
    [0, 3, 1, 0]
]
```

**Explanation:** Zeroes at positions (0, 0) and (0, 3). Row 0 is entirely zeroed out. Columns 0 and 3 are entirely zeroed out.

### Example 3

**Input:**
```
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]
```

**Output:**
```
[
    [1, 2, 3],
    [4, 5, 6]
]
```

**Explanation:** No zeroes in the matrix, so nothing changes.

---

## Solutions

### Approach 1 — Extra Matrix (Copy)

**Intuition**

The simplest approach: make a copy of the entire matrix, scan the copy for zeroes, and zero out rows and columns in the original. This avoids the problem of zeroes propagating incorrectly during modification.

**Algorithm**

1. Create a deep copy of the matrix.
2. Scan the copy. For each cell `(i, j)` that is `0`:
   - Set every element in row `i` of the original matrix to `0`.
   - Set every element in column `j` of the original matrix to `0`.

**Code**

```python
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        import copy
        m, n = len(matrix), len(matrix[0])
        snapshot = copy.deepcopy(matrix)

        for i in range(m):
            for j in range(n):
                if snapshot[i][j] == 0:
                    for col in range(n):
                        matrix[i][col] = 0
                    for row in range(m):
                        matrix[row][j] = 0
```

**Complexity**

- **Time: O(m * n * (m + n))** — For each zero found, we zero out an entire row (n operations) and column (m operations).
- **Space: O(m * n)** — A full copy of the matrix is stored.

**When to use this approach**

- **Best when:** You need the simplest possible implementation and memory is not a concern.
- **Avoid when:** The matrix is large or space efficiency matters. This is the least efficient approach.

---

### Approach 2 — Row and Column Sets

**Intuition**

Instead of copying the entire matrix, just record *which* rows and *which* columns contain a zero. Then make a second pass to apply the zeroing. Two sets — one for rows, one for columns — are sufficient.

**Algorithm**

1. Initialize two empty sets: `zero_rows` and `zero_cols`.
2. First pass: scan the matrix. For each cell `(i, j)` that is `0`, add `i` to `zero_rows` and `j` to `zero_cols`.
3. Second pass: for each cell `(i, j)`, if `i` is in `zero_rows` or `j` is in `zero_cols`, set `matrix[i][j] = 0`.

**Code**

```python
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m, n = len(matrix), len(matrix[0])
        zero_rows = set()  # rows that contain at least one zero
        zero_cols = set()  # columns that contain at least one zero

        # First pass: record which rows and columns need zeroing
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    zero_rows.add(i)
                    zero_cols.add(j)

        # Second pass: zero out cells in any marked row or column
        for i in range(m):
            for j in range(n):
                if i in zero_rows or j in zero_cols:
                    matrix[i][j] = 0
```

**Complexity**

- **Time: O(m * n)** — Two full passes over the matrix, each doing O(1) work per cell.
- **Space: O(m + n)** — At most m row indices and n column indices are stored.

**When to use this approach**

- **Best when:** You want a clean, easy-to-understand O(m * n) solution and O(m + n) space is acceptable.
- **Avoid when:** The follow-up asks for O(1) space.

---

### Approach 3 — First Row and Column as Markers (O(1) Space)

**Intuition**

Instead of using separate sets, we use the matrix's own first row and first column as marker arrays. If cell `(i, j)` is zero, we set `matrix[i][0] = 0` (marking row `i`) and `matrix[0][j] = 0` (marking column `j`). Since the first row and first column overlap at cell `(0, 0)`, we use a separate boolean to track whether the first column itself needs to be zeroed.

**Algorithm**

1. Use a boolean `first_col_zero` to track if column 0 should be zeroed (since `matrix[0][0]` is shared).
2. First pass (top-to-bottom): for each cell `(i, j)` that is `0`:
   - If `j == 0`, set `first_col_zero = True`.
   - Otherwise, set `matrix[i][0] = 0` and `matrix[0][j] = 0`.
3. Second pass (rows 1..m-1, columns 1..n-1): if `matrix[i][0] == 0` or `matrix[0][j] == 0`, set `matrix[i][j] = 0`.
4. If `matrix[0][0] == 0`, zero out the entire first row.
5. If `first_col_zero`, zero out the entire first column.

**Code**

```python
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m, n = len(matrix), len(matrix[0])
        first_col_zero = False  # separate flag for column 0

        # First pass: use first row and first column as markers
        for i in range(m):
            if matrix[i][0] == 0:
                first_col_zero = True  # column 0 needs zeroing
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0  # mark this row
                    matrix[0][j] = 0  # mark this column

        # Second pass: zero cells based on markers (skip row 0 and col 0)
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        # Handle first row: if matrix[0][0] is 0, zero the entire first row
        if matrix[0][0] == 0:
            for j in range(n):
                matrix[0][j] = 0

        # Handle first column: if the flag is set, zero the entire first column
        if first_col_zero:
            for i in range(m):
                matrix[i][0] = 0
```

**Complexity**

- **Time: O(m * n)** — Two passes over the matrix, each O(m * n).
- **Space: O(1)** — Only a single boolean variable is used beyond the input matrix. The first row and column serve as the marker storage.

**When to use this approach**

- **Best when:** The problem requires O(1) extra space, or you are in an interview and want to demonstrate the optimal solution.
- **Avoid when:** Code clarity is more important than space optimization. This approach is trickier to implement correctly due to the order-sensitive handling of the first row and column.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Extra Matrix (Copy) | O(m*n*(m+n)) | O(m*n) | Simplest implementation, small matrices |
| Row and Column Sets | O(m*n) | O(m+n) | Clean and efficient, most practical use cases |
| First Row/Col as Markers | O(m*n) | O(1) | Interviews, follow-up constraint, space-critical |

---

## Key Takeaway

Set Matrix Zeroes illustrates a powerful technique: **using the input data structure itself as auxiliary storage**. Instead of allocating separate space to track which rows and columns need zeroing, we repurpose the first row and first column of the matrix as marker arrays. This pattern — overwriting input cells with metadata during a first pass, then using that metadata in a second pass — appears frequently in problems that demand O(1) extra space. The critical detail is handling the overlap carefully (here, cell `(0,0)` serves double duty) and processing in the correct order so that markers are not destroyed before they are consumed.

---

## Related Problems

- **[48. Rotate Image](https://leetcode.com/problems/rotate-image/)** — Another in-place matrix transformation requiring careful order of operations.
- **[289. Game of Life](https://leetcode.com/problems/game-of-life/)** — Uses the input matrix to encode both old and new states simultaneously, a similar "input as storage" technique.
- **[36. Valid Sudoku](https://leetcode.com/problems/valid-sudoku/)** — Row/column/box tracking with sets, similar bookkeeping pattern.
- **[54. Spiral Matrix](https://leetcode.com/problems/spiral-matrix/)** — Matrix traversal with boundary management.
- **[240. Search a 2D Matrix II](https://leetcode.com/problems/search-a-2d-matrix-ii/)** — Leveraging matrix structure for efficient search.
