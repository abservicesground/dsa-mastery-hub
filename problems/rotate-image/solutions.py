# Problem: 48. Rotate Image
# Link: https://leetcode.com/problems/rotate-image/
# Original baseline credit: Gregory Hogg (@gahogg)

from typing import List


# ============================================================================
# Approach 1: Transpose + Reflect — O(n^2) time, O(1) space
# ============================================================================

class TransposeAndReflect:
    """
    Rotate 90° clockwise by decomposing into two steps:
      1. Transpose — mirror across the main diagonal.
      2. Reflect  — reverse each row.
    The composed mapping (i, j) → (j, i) → (j, n-1-i) equals a 90° clockwise
    rotation.  This is Gregory Hogg's baseline approach.
    """

    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)

        # --- Step 1: Transpose (swap matrix[i][j] with matrix[j][i]) ---
        for i in range(n):
            for j in range(i + 1, n):             # only upper triangle to avoid double-swap
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # --- Step 2: Reflect horizontally (reverse each row) ---
        for row in matrix:
            row.reverse()                          # in-place reversal, O(1) extra space


# ============================================================================
# Approach 2: Four-way Swap (Layer-by-layer) — O(n^2) time, O(1) space
# ============================================================================

class FourWaySwap:
    """
    Rotate elements directly by processing concentric layers from outside in.
    Within each layer, four elements that form a rotation cycle are moved into
    their final positions with a single four-way swap:

        top → right → bottom → left → top

    Only one temp variable is needed per cycle.
    """

    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)

        for layer in range(n // 2):                # process each concentric layer
            first = layer                          # first index in this layer
            last = n - 1 - layer                   # last index in this layer

            for pos in range(first, last):         # iterate over positions in the layer
                offset = pos - first               # how far along the edge we are

                # save the top element
                top = matrix[first][pos]

                # move left → top
                matrix[first][pos] = matrix[last - offset][first]

                # move bottom → left
                matrix[last - offset][first] = matrix[last][last - offset]

                # move right → bottom
                matrix[last][last - offset] = matrix[pos][last]

                # move saved top → right
                matrix[pos][last] = top
