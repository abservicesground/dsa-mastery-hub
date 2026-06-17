# 54. Spiral Matrix
# Original baseline solution credit: Gregory Hogg (@gahogg) https://github.com/gahogg/Leetcode-Solutions

from typing import List


# ---------------------------------------------------------------------------
# Solution 1: Boundary Shrinking with Four Walls
# ---------------------------------------------------------------------------
# Intuition:
#   Maintain four boundary pointers (top, bottom, left, right) that define
#   the unexplored region. Traverse one edge at a time, then move the
#   corresponding boundary inward.
#
# Algorithm:
#   1. Set top=0, bottom=m-1, left=0, right=n-1.
#   2. While boundaries haven't crossed:
#      - Go right along top row, shrink top.
#      - Go down along right column, shrink right.
#      - Go left along bottom row (if top <= bottom), shrink bottom.
#      - Go up along left column (if left <= right), shrink left.
#   3. Return collected elements.
#
# Complexity: Time O(m*n) | Space O(1) (excluding output)
#
# When to use:
#   The go-to approach for spiral traversal. Handles all rectangular shapes
#   cleanly with minimal index math.
# ---------------------------------------------------------------------------

def spiral_order_boundary_shrinking(matrix: List[List[int]]) -> List[int]:
    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1

    while top <= bottom and left <= right:
        # Traverse the top row from left to right
        for col in range(left, right + 1):
            result.append(matrix[top][col])
        top += 1  # shrink top wall downward

        # Traverse the right column from top to bottom
        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1  # shrink right wall leftward

        # Traverse the bottom row from right to left (if rows remain)
        if top <= bottom:
            for col in range(right, left - 1, -1):
                result.append(matrix[bottom][col])
            bottom -= 1  # shrink bottom wall upward

        # Traverse the left column from bottom to top (if columns remain)
        if left <= right:
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1  # shrink left wall rightward

    return result


# ---------------------------------------------------------------------------
# Solution 2: Layer-by-Layer Peeling
# ---------------------------------------------------------------------------
# Intuition:
#   View the matrix as concentric rectangular rings. For each ring (layer),
#   collect elements in clockwise order: top row, right column, bottom row
#   (reversed), left column (reversed). Handle single-row or single-column
#   layers as special cases to avoid double-counting.
#
# Algorithm:
#   1. Compute number of layers = (min(m, n) + 1) // 2.
#   2. For each layer k:
#      - Top row:    matrix[k][k .. n-1-k]
#      - Right col:  matrix[k+1 .. m-1-k][n-1-k]
#      - Bottom row: matrix[m-1-k][n-2-k .. k]  (only if distinct from top)
#      - Left col:   matrix[m-2-k .. k+1][k]    (only if distinct from right)
#   3. Return collected elements.
#
# Complexity: Time O(m*n) | Space O(1) (excluding output)
#
# When to use:
#   When you need to reason about or transform individual rings of the
#   matrix independently.
# ---------------------------------------------------------------------------

def spiral_order_layer_peeling(matrix: List[List[int]]) -> List[int]:
    rows, cols = len(matrix), len(matrix[0])
    num_layers = (min(rows, cols) + 1) // 2
    result = []

    for layer in range(num_layers):
        # Top row of this layer: left to right
        for col in range(layer, cols - layer):
            result.append(matrix[layer][col])

        # Right column of this layer: top+1 to bottom
        for row in range(layer + 1, rows - layer):
            result.append(matrix[row][cols - 1 - layer])

        # Bottom row of this layer: right-1 to left (skip if same as top row)
        if layer != rows - 1 - layer:
            for col in range(cols - 2 - layer, layer - 1, -1):
                result.append(matrix[rows - 1 - layer][col])

        # Left column of this layer: bottom-1 to top+1 (skip if same as right col)
        if layer != cols - 1 - layer:
            for row in range(rows - 2 - layer, layer, -1):
                result.append(matrix[row][layer])

    return result


# ---------------------------------------------------------------------------
# Quick verification
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    tests = [
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 2, 3, 6, 9, 8, 7, 4, 5]),
        ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]),
        ([[7]], [7]),
    ]

    for matrix, expected in tests:
        assert spiral_order_boundary_shrinking(matrix) == expected, f"Boundary failed for {matrix}"
        assert spiral_order_layer_peeling(matrix) == expected, f"Layer failed for {matrix}"

    print("All tests passed.")
