# 54. Spiral Matrix

> Original baseline solution credit: Gregory Hogg (@gahogg) https://github.com/gahogg/Leetcode-Solutions

## Problem Statement

Given an `m x n` matrix, return all elements of the matrix in spiral order (clockwise from the outer layer inward).

### Constraints

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 10`
- `-100 <= matrix[i][j] <= 100`

## Examples

### Example 1

```
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,2,3,6,9,8,7,4,5]
```

```
1 → 2 → 3
            ↓
4 → 5   6
↑       ↓
7 ← 8 ← 9
```

### Example 2

```
Input: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
Output: [1,2,3,4,8,12,11,10,9,5,6,7]
```

### Example 3

```
Input: matrix = [[7]]
Output: [7]
```

## Solutions

### Solution 1: Boundary Shrinking with Four Walls

#### Intuition

Imagine the matrix surrounded by four walls: top, bottom, left, and right. We traverse along one wall at a time (right across the top row, down the right column, left across the bottom row, up the left column), then shrink that wall inward. Repeat until all walls have collapsed past each other.

#### Algorithm

1. Initialize four boundary pointers: `top = 0`, `bottom = m-1`, `left = 0`, `right = n-1`.
2. While `top <= bottom` and `left <= right`:
   - Traverse left to right along the `top` row, then increment `top`.
   - Traverse top to bottom along the `right` column, then decrement `right`.
   - If `top <= bottom`, traverse right to left along the `bottom` row, then decrement `bottom`.
   - If `left <= right`, traverse bottom to top along the `left` column, then increment `left`.
3. Return the collected elements.

#### Complexity

- **Time:** O(m * n) -- every element is visited exactly once.
- **Space:** O(1) -- excluding the output array, only a few pointers are used.

#### When to Use

Best as the default approach. Clean, intuitive, and handles rectangular matrices naturally without any extra bookkeeping.

---

### Solution 2: Layer-by-Layer Peeling

#### Intuition

Think of the matrix as concentric rectangular rings (layers). The outermost ring is layer 0, the next inner ring is layer 1, and so on. For each layer, we peel off the top row, right column, bottom row, and left column in order.

#### Algorithm

1. Compute the number of layers: `layers = (min(m, n) + 1) // 2`.
2. For each layer `k` from `0` to `layers - 1`:
   - Collect top row: columns `k` to `n-1-k`.
   - Collect right column: rows `k+1` to `m-1-k`.
   - If the layer has a distinct bottom row (`k != m-1-k`), collect bottom row: columns `n-2-k` down to `k`.
   - If the layer has a distinct left column (`k != n-1-k`), collect left column: rows `m-2-k` down to `k+1`.
3. Return the collected elements.

#### Complexity

- **Time:** O(m * n) -- every element is visited exactly once.
- **Space:** O(1) -- excluding the output array, only loop variables are used.

#### When to Use

Useful when you need to process the matrix in discrete ring-shaped layers, for example when the problem asks you to transform each ring independently.

## Comparison Table

| Aspect | Boundary Shrinking | Layer-by-Layer Peeling |
|---|---|---|
| Time Complexity | O(m * n) | O(m * n) |
| Space Complexity | O(1) | O(1) |
| Core Idea | Move four wall pointers inward | Iterate over concentric rings |
| Edge Case Handling | Naturally handled by boundary checks | Requires explicit single-row/column checks |
| Code Clarity | Very readable, linear flow | Slightly more index math |
| Best For | General-purpose spiral traversal | Problems that treat each ring separately |

## Key Takeaway

Spiral traversal is fundamentally about managing boundaries. Whether you shrink four walls or iterate layer by layer, the critical insight is the same: after processing one side, contract the boundary so you never revisit elements. The boundary-shrinking approach is generally preferred for its simplicity and minimal index arithmetic.

## Related Problems

- [59. Spiral Matrix II](https://leetcode.com/problems/spiral-matrix-ii/) -- Fill a matrix in spiral order instead of reading it.
- [885. Spiral Matrix III](https://leetcode.com/problems/spiral-matrix-iii/) -- Walk in a spiral from a starting position on a grid.
- [2326. Spiral Matrix IV](https://leetcode.com/problems/spiral-matrix-iv/) -- Fill a spiral matrix from a linked list.
- [48. Rotate Image](https://leetcode.com/problems/rotate-image/) -- Another matrix traversal requiring boundary management.
