"""
Set Matrix Zeroes — LeetCode #73 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches: extra matrix copy, row/column sets,
and first row/column as markers (O(1) space).
"""

import copy


# ==============================================================================
# Approach 1: Extra Matrix (Copy)
# ==============================================================================
# Time:  O(m * n * (m + n)) — for each zero, zero out its row and column
# Space: O(m * n)           — full copy of the matrix

class ExtraMatrixSolution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m, n = len(matrix), len(matrix[0])
        snapshot = copy.deepcopy(matrix)  # preserve original values

        for i in range(m):
            for j in range(n):
                if snapshot[i][j] == 0:
                    # Zero out entire row i in the original matrix
                    for col in range(n):
                        matrix[i][col] = 0
                    # Zero out entire column j in the original matrix
                    for row in range(m):
                        matrix[row][j] = 0


# ==============================================================================
# Approach 2: Row and Column Sets
# ==============================================================================
# Time:  O(m * n) — two passes over the matrix
# Space: O(m + n) — sets to record which rows and columns contain zeroes

class RowColSetsSolution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m, n = len(matrix), len(matrix[0])
        zero_rows = set()  # rows that contain at least one zero
        zero_cols = set()  # columns that contain at least one zero

        # First pass: find all zero positions
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    zero_rows.add(i)
                    zero_cols.add(j)

        # Second pass: zero out any cell in a marked row or column
        for i in range(m):
            for j in range(n):
                if i in zero_rows or j in zero_cols:
                    matrix[i][j] = 0


# ==============================================================================
# Approach 3: First Row and Column as Markers (O(1) Space)
# ==============================================================================
# Time:  O(m * n) — two passes over the matrix
# Space: O(1)     — only a single boolean flag beyond the input

class ConstantSpaceSolution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m, n = len(matrix), len(matrix[0])
        first_col_zero = False  # tracks whether column 0 should be zeroed

        # First pass: mark rows and columns using matrix[i][0] and matrix[0][j]
        for i in range(m):
            if matrix[i][0] == 0:
                first_col_zero = True  # column 0 itself contains a zero
            for j in range(1, n):  # start at column 1 (column 0 handled separately)
                if matrix[i][j] == 0:
                    matrix[i][0] = 0  # mark row i for zeroing
                    matrix[0][j] = 0  # mark column j for zeroing

        # Second pass: zero cells based on markers (process rows 1..m-1, cols 1..n-1)
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        # Handle first row: matrix[0][0] == 0 means row 0 had a zero (or was marked)
        if matrix[0][0] == 0:
            for j in range(n):
                matrix[0][j] = 0

        # Handle first column last (so markers in column 0 are not destroyed early)
        if first_col_zero:
            for i in range(m):
                matrix[i][0] = 0


# ==============================================================================
# LeetCode submission (uses the O(1) space approach)
# ==============================================================================

class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m, n = len(matrix), len(matrix[0])
        first_col_zero = False
        for i in range(m):
            if matrix[i][0] == 0:
                first_col_zero = True
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0
        if matrix[0][0] == 0:
            for j in range(n):
                matrix[0][j] = 0
        if first_col_zero:
            for i in range(m):
                matrix[i][0] = 0
