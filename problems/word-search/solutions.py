# 79. Word Search
# Original baseline solution credit: Gregory Hogg (@gahogg) https://github.com/gahogg/Leetcode-Solutions

from typing import List
from collections import Counter


# ---------------------------------------------------------------------------
# Solution 1: Basic Backtracking with Board Marking
# ---------------------------------------------------------------------------
# Intuition:
#   Try every cell as a starting point. At each step, mark the current cell
#   as visited by overwriting it with '#', explore all four neighbors for the
#   next character, then restore the original value (backtrack). If we match
#   every character in the word, return True.
#
# Algorithm:
#   1. For each cell matching word[0], launch DFS.
#   2. DFS(r, c, idx): check bounds and character match, mark cell, recurse
#      into 4 neighbors with idx+1, restore cell, return result.
#   3. Base case: idx == len(word) means full match.
#
# Complexity: Time O(m*n*4^L) | Space O(L) for recursion stack
#
# When to use:
#   Standard approach for grid word search. Simple and correct for small
#   boards and short words.
# ---------------------------------------------------------------------------

def word_search_basic_backtracking(board: List[List[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])

    def backtrack(row: int, col: int, char_idx: int) -> bool:
        # All characters matched -- word found
        if char_idx == len(word):
            return True

        # Out of bounds or character mismatch
        if (row < 0 or row >= rows or
            col < 0 or col >= cols or
            board[row][col] != word[char_idx]):
            return False

        # Mark cell as visited by saving and replacing with sentinel
        original_char = board[row][col]
        board[row][col] = '#'

        # Explore all four adjacent neighbors
        found = (backtrack(row + 1, col, char_idx + 1) or  # down
                 backtrack(row - 1, col, char_idx + 1) or  # up
                 backtrack(row, col + 1, char_idx + 1) or  # right
                 backtrack(row, col - 1, char_idx + 1))    # left

        # Restore the cell (backtrack)
        board[row][col] = original_char
        return found

    # Try every cell as a potential starting point
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == word[0] and backtrack(r, c, 0):
                return True

    return False


# ---------------------------------------------------------------------------
# Solution 2: Optimized Backtracking with Early Termination
# ---------------------------------------------------------------------------
# Intuition:
#   Before running any DFS, do a cheap frequency check: if the word contains
#   a character that doesn't appear enough times on the board, return False
#   immediately. Also, if the last character of the word is more common on
#   the board than the first, reverse the word so DFS starts from the rarer
#   end, pruning more branches near the root of the search tree.
#
# Algorithm:
#   1. Count character frequencies on the board and in the word.
#   2. If any word character exceeds its board count, return False.
#   3. If word[-1] is more frequent than word[0] on the board, reverse word.
#   4. Run the same backtracking DFS as Solution 1.
#
# Complexity: Time O(m*n*4^L) worst case, much better average case
#             Space O(L) for recursion stack + O(1) for frequency counter
#
# When to use:
#   When the board has many repeated characters or the word is unlikely to
#   exist. The frequency pre-check catches impossible cases in O(m*n) time,
#   and word reversal reduces average branching.
# ---------------------------------------------------------------------------

def word_search_optimized_backtracking(board: List[List[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])

    # --- Early termination: character frequency check ---
    board_char_counts = Counter()
    for r in range(rows):
        for c in range(cols):
            board_char_counts[board[r][c]] += 1

    word_char_counts = Counter(word)

    # If any character in the word appears more than available on the board,
    # the word cannot possibly be formed
    for char, count in word_char_counts.items():
        if board_char_counts[char] < count:
            return False

    # --- Word reversal optimization ---
    # Start the search from whichever end of the word has fewer matching
    # cells on the board, so we prune more branches at the top of the tree
    search_word = word
    if board_char_counts[word[-1]] > board_char_counts[word[0]]:
        search_word = word[::-1]

    def backtrack(row: int, col: int, char_idx: int) -> bool:
        # All characters matched -- word found
        if char_idx == len(search_word):
            return True

        # Out of bounds or character mismatch
        if (row < 0 or row >= rows or
            col < 0 or col >= cols or
            board[row][col] != search_word[char_idx]):
            return False

        # Mark cell as visited
        original_char = board[row][col]
        board[row][col] = '#'

        # Explore all four adjacent neighbors
        found = (backtrack(row + 1, col, char_idx + 1) or  # down
                 backtrack(row - 1, col, char_idx + 1) or  # up
                 backtrack(row, col + 1, char_idx + 1) or  # right
                 backtrack(row, col - 1, char_idx + 1))    # left

        # Restore the cell (backtrack)
        board[row][col] = original_char
        return found

    # Try every cell as a potential starting point
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == search_word[0] and backtrack(r, c, 0):
                return True

    return False


# ---------------------------------------------------------------------------
# Quick verification
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # Deep copy helper since backtracking modifies the board in place
    def copy_board(b):
        return [row[:] for row in b]

    board = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"],
    ]

    tests = [
        ("ABCCED", True),
        ("SEE", True),
        ("ABCB", False),
    ]

    for word, expected in tests:
        b1 = copy_board(board)
        assert word_search_basic_backtracking(b1, word) == expected, \
            f"Basic failed for '{word}'"

        b2 = copy_board(board)
        assert word_search_optimized_backtracking(b2, word) == expected, \
            f"Optimized failed for '{word}'"

    print("All tests passed.")
