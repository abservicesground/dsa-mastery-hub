# ============================================================================
# 22. Generate Parentheses
# ============================================================================
# Baseline solution credit: Gregory Hogg
# Source: https://github.com/gahogg/Leetcode-Solutions
# ============================================================================

from typing import List
from collections import deque


# ============================================================================
# Approach 1: Backtracking with Open/Close Counts (DFS)
# ============================================================================
# Track how many '(' and ')' have been placed so far.
# Only add '(' if open_count < n.
# Only add ')' if close_count < open_count (ensures valid nesting).
# Every path reaching length 2n is guaranteed valid -- no filtering needed.
#
# Time:  O(4^n / sqrt(n))  -- bounded by the n-th Catalan number
# Space: O(n)              -- recursion depth is 2n; current path uses O(n)
# ============================================================================

class Solution:
    def generateParenthesisBacktracking(self, n: int) -> List[str]:
        result = []       # collects all valid combinations
        current = []      # mutable list used to build the current string

        def backtrack(open_count: int, close_count: int) -> None:
            # Base case: we've placed all 2n characters
            if len(current) == 2 * n:
                result.append("".join(current))  # snapshot the current path
                return

            # Choice 1: place '(' if we haven't used all n opening parens
            if open_count < n:
                current.append("(")
                backtrack(open_count + 1, close_count)
                current.pop()  # backtrack: undo the choice

            # Choice 2: place ')' if there's an unmatched '(' to close
            if close_count < open_count:
                current.append(")")
                backtrack(open_count, close_count + 1)
                current.pop()  # backtrack: undo the choice

        backtrack(0, 0)  # start with zero open and zero close
        return result


# ============================================================================
# Approach 2: BFS / Iterative Generation
# ============================================================================
# Build valid strings level-by-level using a queue.
# Each state is (partial_string, open_count, close_count).
# Expand states by appending '(' or ')' where the constraints allow.
# Complete strings (length 2n) are collected as results.
#
# Time:  O(4^n / sqrt(n))  -- same valid sequences are generated
# Space: O(4^n / sqrt(n))  -- queue stores all partial states at widest level
# ============================================================================

class SolutionBFS:
    def generateParenthesisBFS(self, n: int) -> List[str]:
        result = []

        # Queue entries: (current_string, open_count, close_count)
        queue = deque([("", 0, 0)])

        while queue:
            current_str, open_count, close_count = queue.popleft()

            # If we've built a complete string, it's valid by construction
            if len(current_str) == 2 * n:
                result.append(current_str)
                continue  # nothing more to expand from a complete string

            # Expand: add '(' if we still have opening parens available
            if open_count < n:
                queue.append((current_str + "(", open_count + 1, close_count))

            # Expand: add ')' if there's an unmatched '(' to close
            if close_count < open_count:
                queue.append((current_str + ")", open_count, close_count + 1))

        return result


# ============================================================================
# Quick verification
# ============================================================================
if __name__ == "__main__":
    sol_bt = Solution()
    sol_bfs = SolutionBFS()

    for n in range(1, 5):
        bt_result = sol_bt.generateParenthesisBacktracking(n)
        bfs_result = sol_bfs.generateParenthesisBFS(n)
        assert sorted(bt_result) == sorted(bfs_result), f"Mismatch at n={n}"
        print(f"n={n}: {bt_result}")

    print("All tests passed.")
