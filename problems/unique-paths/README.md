# Unique Paths

**LeetCode #62** | Medium | Dynamic Programming, Math, Combinatorics

## Problem Statement

There is a robot on an `m x n` grid. The robot starts at the **top-left corner** (`grid[0][0]`) and wants to reach the **bottom-right corner** (`grid[m-1][n-1]`). The robot can only move either **down** or **right** at any point in time.

Given the two integers `m` and `n`, return the number of possible **unique paths** the robot can take to reach the bottom-right corner.

**Constraints:**
- `1 <= m, n <= 100`

---

## Examples

### Example 1

**Input:** `m = 3`, `n = 7`
**Output:** `28`

**Trace:**
- The robot must make exactly 2 moves down and 6 moves right (total 8 moves).
- The number of unique orderings of those moves is C(8, 2) = 28.
- For small grids we can verify with DP:
  - Row 0: `[1, 1, 1, 1, 1, 1, 1]` (only rightward moves)
  - Row 1: `[1, 2, 3, 4, 5, 6, 7]`
  - Row 2: `[1, 3, 6, 10, 15, 21, 28]`
- Answer: 28.

### Example 2

**Input:** `m = 3`, `n = 2`
**Output:** `3`

**Trace:**
- The robot must make 2 down-moves and 1 right-move (total 3 moves).
- Possible orderings: DRD, DDR, RDD — exactly 3 paths.
- DP verification:
  - Row 0: `[1, 1]`
  - Row 1: `[1, 2]`
  - Row 2: `[1, 3]`
- Answer: 3.

### Example 3

**Input:** `m = 1`, `n = 1`
**Output:** `1`

**Trace:**
- The robot is already at the destination. There is exactly 1 path (do nothing).
- Answer: 1.

---

## Solutions

### Approach 1 — 2D Dynamic Programming

**Intuition**

Define `dp[i][j]` as the number of unique paths from the top-left corner to cell `(i, j)`. The robot can only arrive at `(i, j)` from the cell directly above `(i-1, j)` or directly to the left `(i, j-1)`. So the recurrence is `dp[i][j] = dp[i-1][j] + dp[i][j-1]`. The entire first row and first column have exactly 1 path each (all-right or all-down), which serves as our base case.

**Algorithm**

1. Create an `m x n` table `dp` initialized to 0.
2. Set `dp[i][0] = 1` for all rows and `dp[0][j] = 1` for all columns.
3. For each cell `(i, j)` where `i >= 1` and `j >= 1`:
   - `dp[i][j] = dp[i-1][j] + dp[i][j-1]`
4. Return `dp[m-1][n-1]`.

**Code**

```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0] * n for _ in range(m)]
        for i in range(m):
            dp[i][0] = 1
        for j in range(n):
            dp[0][j] = 1
        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = dp[i-1][j] + dp[i][j-1]
        return dp[m-1][n-1]
```

**Complexity**

- **Time: O(m * n)** — We fill every cell of the `m x n` grid exactly once.
- **Space: O(m * n)** — The full 2D table is stored.

**When to use this approach**

- **Best when:** You want a clear, visual understanding of how paths accumulate across the grid, or you need to inspect intermediate values for debugging.
- **Avoid when:** `m` and `n` are large enough that storing the full grid is wasteful (though for the given constraints of 100x100 this is fine).

---

### Approach 2 — 1D Dynamic Programming (Space-Optimized)

**Intuition**

Notice that when computing row `i`, we only need the values from row `i-1` (the cell above) and the current row (the cell to the left). So we can collapse the 2D table into a single 1D array of length `n`. We update it left to right: before updating `dp[j]`, its value is still the "cell above" from the previous row, and `dp[j-1]` has already been updated to the current row's value. Adding them gives `dp[i][j] = dp[i-1][j] + dp[i][j-1]` using only O(n) space.

**Algorithm**

1. Create a 1D array `dp` of size `n`, initialized to all 1s (representing the first row).
2. For each row from 1 to `m-1`:
   - For each column from 1 to `n-1`:
     - `dp[j] += dp[j-1]` (dp[j] already holds the value from the row above; dp[j-1] holds the left neighbor in the current row).
3. Return `dp[n-1]`.

**Code**

```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n
        for i in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j-1]
        return dp[n-1]
```

**Complexity**

- **Time: O(m * n)** — Same nested iteration as the 2D approach.
- **Space: O(n)** — Only a single row is stored.

**When to use this approach**

- **Best when:** You want optimal DP with minimal space, or during interviews to demonstrate space optimization awareness.
- **Avoid when:** You need to trace back the actual path (the full 2D table makes backtracking easier).

---

### Approach 3 — Math (Combinatorics)

**Intuition**

The robot must make exactly `m - 1` downward moves and `n - 1` rightward moves, for a total of `m + n - 2` moves. The number of unique paths equals the number of ways to choose which of those moves are downward (or rightward). This is the binomial coefficient C(m + n - 2, m - 1). We can compute this directly using the multiplicative formula without building Pascal's triangle or a DP table.

**Algorithm**

1. Compute `C(m + n - 2, m - 1)` using the formula:
   - `C(a, b) = a! / (b! * (a-b)!)`
   - To avoid large intermediate factorials, use the multiplicative approach:
     - `result = 1`
     - For `i` from 1 to `min(m-1, n-1)`: `result = result * (m + n - 1 - i) / i`
2. Return the result as an integer.

**Code**

```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        from math import comb
        return comb(m + n - 2, m - 1)
```

**Complexity**

- **Time: O(m + n)** — Computing the binomial coefficient involves at most `min(m, n)` multiplications and divisions (or O(m+n) using factorial-based computation).
- **Space: O(1)** — Only a constant number of variables are used.

**When to use this approach**

- **Best when:** You want the mathematically optimal solution with O(1) space and near-constant time. Also excellent for impressing interviewers with combinatorial insight.
- **Avoid when:** The problem has obstacles or variable costs (the closed-form formula no longer applies).

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| 2D Dynamic Programming | O(m * n) | O(m * n) | Clear visualization of the DP table |
| 1D Dynamic Programming | O(m * n) | O(n) | Space-efficient DP, interview demonstrations |
| Math (Combinatorics) | O(m + n) | O(1) | Optimal solution, mathematical elegance |

---

## Key Takeaway

Grid path counting is a **combinatorics problem disguised as DP**. While the DP approach is a natural way to think about it (each cell's paths = sum of the cell above and to the left), the underlying math is simply choosing which moves go down out of the total moves — a binomial coefficient. Recognizing that a path on an `m x n` grid corresponds to arranging `m - 1` D-moves and `n - 1` R-moves lets you jump straight to C(m+n-2, m-1) in O(1) space. However, the DP approach generalizes to grids with obstacles (Unique Paths II), weighted cells (Minimum Path Sum), and other variants where the closed-form breaks down.

---

## Related Problems

- **[63. Unique Paths II](https://leetcode.com/problems/unique-paths-ii/)** — Same grid traversal but with obstacles blocking certain cells; the combinatorics shortcut no longer applies, requiring DP.
- **[64. Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/)** — Instead of counting paths, minimize the sum of values along a path; same DP structure with `min` instead of `+`.
- **[174. Dungeon Game](https://leetcode.com/problems/dungeon-game/)** — Navigate a grid with health constraints; requires reverse DP from bottom-right to top-left.
- **[120. Triangle](https://leetcode.com/problems/triangle/)** — Minimum path sum in a triangle; same 1D DP optimization technique applies.
- **[931. Minimum Falling Path Sum](https://leetcode.com/problems/minimum-falling-path-sum/)** — Grid DP with three movement directions (down-left, down, down-right).
