# ============================================================
# Problem: Valid Sudoku (LeetCode #36)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Hash Sets ---
# Time: O(1) | Space: O(1)  (fixed 9x9 board)
class HashSetSolution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                num = board[r][c]
                if num == '.':
                    continue

                box_idx = (r // 3) * 3 + c // 3

                if num in rows[r] or num in cols[c] or num in boxes[box_idx]:
                    return False

                rows[r].add(num)
                cols[c].add(num)
                boxes[box_idx].add(num)

        return True


# --- LeetCode Submission ---
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        for r in range(9):
            for c in range(9):
                num = board[r][c]
                if num == '.':
                    continue
                box_idx = (r // 3) * 3 + c // 3
                if num in rows[r] or num in cols[c] or num in boxes[box_idx]:
                    return False
                rows[r].add(num)
                cols[c].add(num)
                boxes[box_idx].add(num)
        return True
