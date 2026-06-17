# ============================================================
# Problem: N-Queens (LeetCode #51)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Backtracking ---
# Time: O(n!) | Space: O(n^2)
class BacktrackSolution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        result = []
        cols = set()
        diag = set()        # row - col is constant on a diagonal
        anti_diag = set()    # row + col is constant on an anti-diagonal
        board = [['.'] * n for _ in range(n)]

        def backtrack(row):
            if row == n:
                result.append([''.join(r) for r in board])
                return
            for col in range(n):
                if col in cols or (row - col) in diag or (row + col) in anti_diag:
                    continue
                # Place queen
                cols.add(col)
                diag.add(row - col)
                anti_diag.add(row + col)
                board[row][col] = 'Q'

                backtrack(row + 1)

                # Remove queen
                board[row][col] = '.'
                cols.remove(col)
                diag.remove(row - col)
                anti_diag.remove(row + col)

        backtrack(0)
        return result


# --- LeetCode Submission ---
class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        result = []
        cols, diag, anti_diag = set(), set(), set()
        board = [['.'] * n for _ in range(n)]
        def backtrack(row):
            if row == n:
                result.append([''.join(r) for r in board])
                return
            for col in range(n):
                if col in cols or (row - col) in diag or (row + col) in anti_diag:
                    continue
                cols.add(col); diag.add(row - col); anti_diag.add(row + col)
                board[row][col] = 'Q'
                backtrack(row + 1)
                board[row][col] = '.'
                cols.remove(col); diag.remove(row - col); anti_diag.remove(row + col)
        backtrack(0)
        return result
