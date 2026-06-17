# ============================================================
# Problem: Zigzag Conversion (LeetCode #6)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1: return s
        rows = [''] * numRows
        row, direction = 0, 1
        for c in s:
            rows[row] += c
            if row == 0: direction = 1
            elif row == numRows - 1: direction = -1
            row += direction
        return ''.join(rows)
