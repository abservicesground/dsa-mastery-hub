# 48. Rotate Image

## Problem Statement

Given an `n x n` 2D `matrix` representing an image, rotate the image by 90 degrees clockwise. You must rotate the matrix **in-place** -- do not allocate another 2D matrix for the rotation.

**Constraints:**
- `n == matrix.length == matrix[i].length`
- `1 <= n <= 20`
- `-1000 <= matrix[i][j] <= 1000`

---

## Examples

### Example 1

```
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [[7,4,1],[8,5,2],[9,6,3]]
```

**Trace (Transpose + Reflect):**

```
Original matrix:
  1  2  3
  4  5  6
  7  8  9

Step 1 — Transpose (swap matrix[i][j] with matrix[j][i] for i < j):

  swap(matrix[0][1], matrix[1][0])  →  swap(2, 4)
  swap(matrix[0][2], matrix[2][0])  →  swap(3, 7)
  swap(matrix[1][2], matrix[2][1])  →  swap(6, 8)

  After transpose:
  1  4  7
  2  5  8
  3  6  9

Step 2 — Reflect horizontally (reverse each row):

  row 0: [1,4,7] → [7,4,1]
  row 1: [2,5,8] → [8,5,2]
  row 2: [3,6,9] → [9,6,3]

  After reflect:
  7  4  1
  8  5  2
  9  6  3
```

Result: **[[7,4,1],[8,5,2],[9,6,3]]**.

### Example 2

```
Input: matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
Output: [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]
```

**Trace (Transpose + Reflect):**

```
Original matrix:
   5   1   9  11
   2   4   8  10
  13   3   6   7
  15  14  12  16

After transpose (swap across the main diagonal):
   5   2  13  15
   1   4   3  14
   9   8   6  12
  11  10   7  16

After reflect (reverse each row):
  15  13   2   5
  14   3   4   1
  12   6   8   9
  16   7  10  11
```

Result: **[[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]**.

### Example 3

```
Input: matrix = [[1]]
Output: [[1]]
```

A 1x1 matrix is unchanged by rotation -- no swaps needed.

---

## Solutions

### Approach 1 -- Transpose + Reflect

**Intuition**

A 90-degree clockwise rotation can be decomposed into two simpler operations:

1. **Transpose** -- mirror the matrix across the main diagonal (swap `matrix[i][j]` with `matrix[j][i]`).
2. **Reflect horizontally** -- reverse each row.

Why does this work? Transposing moves element `(i, j)` to `(j, i)`. Reflecting then moves it to `(j, n-1-i)`. The composed mapping `(i, j) → (j, n-1-i)` is exactly the definition of a 90-degree clockwise rotation.

**Algorithm**

1. **Transpose**: for each pair `(i, j)` where `i < j`, swap `matrix[i][j]` and `matrix[j][i]`.
2. **Reflect**: for each row, reverse it in place.

**Code** -- see `solutions.py`, class `TransposeAndReflect`.

**Complexity**

| | Value | Justification |
|---|---|---|
| Time | O(n^2) | Each element is touched once during transpose and once during reflect. |
| Space | O(1) | All swaps are in-place; no extra matrix allocated. |

**When to use this approach**

- The most intuitive and interview-friendly approach -- easy to remember, code, and explain.
- When you want clean, readable code that clearly separates the two logical steps.
- Gregory Hogg's recommended baseline solution.

---

### Approach 2 -- Four-way Swap (Layer-by-layer Rotation)

**Intuition**

Instead of decomposing the rotation into transpose + reflect, we can rotate elements directly by processing the matrix in concentric rectangular layers from outside in. Within each layer, we pick four elements that form a rotation cycle and move all four into their correct positions with a single four-way swap.

For a given element at position `(i, j)` in an `n x n` matrix, the four positions in its rotation cycle are:
- `(i, j)` moves to `(j, n-1-i)`
- `(j, n-1-i)` moves to `(n-1-i, n-1-j)`
- `(n-1-i, n-1-j)` moves to `(n-1-j, i)`
- `(n-1-j, i)` moves to `(i, j)`

We save one element in a temp variable and shift the other three, completing the cycle.

**Algorithm**

1. Loop over layers: `layer` from `0` to `n // 2 - 1`.
2. Within each layer, loop over positions: `pos` from `layer` to `n - 1 - layer - 1`.
3. Compute the four cycle indices and perform the four-way swap:
   - Save `top = matrix[layer][pos]`.
   - Move left to top: `matrix[layer][pos] = matrix[n-1-pos][layer]`.
   - Move bottom to left: `matrix[n-1-pos][layer] = matrix[n-1-layer][n-1-pos]`.
   - Move right to bottom: `matrix[n-1-layer][n-1-pos] = matrix[pos][n-1-layer]`.
   - Move saved top to right: `matrix[pos][n-1-layer] = top`.

**Code** -- see `solutions.py`, class `FourWaySwap`.

**Complexity**

| | Value | Justification |
|---|---|---|
| Time | O(n^2) | Each element is moved exactly once across all layers. |
| Space | O(1) | Only a single temp variable is used for each four-way swap. |

**When to use this approach**

- When you want a single-pass rotation without conceptually splitting into two operations.
- Good for demonstrating deeper understanding of rotation geometry in interviews.
- Generalizes well to counter-clockwise rotation (just reverse the cycle direction).

---

## Approach Comparison

| Approach | Time | Space | Strengths | Weaknesses |
|---|---|---|---|---|
| Transpose + Reflect | O(n^2) | O(1) | Simple to code and explain; two clean passes | Two separate loops over the matrix |
| Four-way Swap | O(n^2) | O(1) | Single-pass; directly rotates elements | Index math is trickier; easier to make off-by-one errors |

---

## Key Takeaway

Rotate Image teaches the powerful technique of **decomposing a complex transformation into simpler, composable operations**. A 90-degree rotation looks hard to do in-place until you realize it equals transpose + reflect -- two operations you can code in your sleep. This decomposition mindset applies broadly: whenever a matrix transformation feels complex, ask whether it can be broken into a sequence of simpler row/column operations (transpose, reverse, flip). The four-way swap alternative reinforces the **rotation-cycle** pattern, where groups of elements trade positions in a closed loop -- a technique that reappears in problems like Rotate Array (#189) and cyclic permutations.

---

## Related Problems

- **54. Spiral Matrix** -- traverse an n x m matrix in spiral order (layer-by-layer traversal).
- **59. Spiral Matrix II** -- fill an n x n matrix in spiral order (same layer logic, different operation).
- **189. Rotate Array** -- rotate a 1D array by k positions (uses the reverse trick, analogous to reflect).
- **867. Transpose Matrix** -- transpose a possibly non-square matrix (the first half of Approach 1).
- **2123. Minimum Operations to Remove Adjacent Ones in Matrix** -- advanced matrix manipulation.
