# ============================================================
# Problem: Word Search II (LeetCode #212)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Trie + Backtracking ---
# Time: O(m * n * 4^L) where L is max word length | Space: O(sum of word lengths)
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None  # Store complete word at terminal node


class TrieBacktrackingSolution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        # Build trie from all words
        root = TrieNode()
        for word in words:
            node = root
            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()
                node = node.children[char]
            node.word = word  # Mark end with the full word

        rows, cols = len(board), len(board[0])
        found = []

        def backtrack(row, col, parent_node):
            char = board[row][col]
            current_node = parent_node.children.get(char)
            if not current_node:
                return

            # Found a word
            if current_node.word:
                found.append(current_node.word)
                current_node.word = None  # Avoid duplicates

            # Mark cell as visited
            board[row][col] = '#'

            # Explore 4 directions
            for delta_row, delta_col in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                new_row, new_col = row + delta_row, col + delta_col
                if (0 <= new_row < rows and 0 <= new_col < cols
                        and board[new_row][new_col] != '#'
                        and board[new_row][new_col] in current_node.children):
                    backtrack(new_row, new_col, current_node)

            # Restore cell
            board[row][col] = char

            # Optimization: prune empty trie branches
            if not current_node.children:
                del parent_node.children[char]

        # Start backtracking from every cell
        for row in range(rows):
            for col in range(cols):
                if board[row][col] in root.children:
                    backtrack(row, col, root)

        return found


# --- Approach 2: Brute Force (Word Search I for each word) ---
# Time: O(W * m * n * 4^L) where W is number of words | Space: O(L)
class BruteForceSolution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        rows, cols = len(board), len(board[0])
        found = []

        def dfs(row, col, word, index):
            if index == len(word):
                return True
            if (row < 0 or row >= rows or col < 0 or col >= cols
                    or board[row][col] != word[index]):
                return False

            # Mark visited
            temp = board[row][col]
            board[row][col] = '#'

            # Explore 4 directions
            result = any(
                dfs(row + dr, col + dc, word, index + 1)
                for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]
            )

            # Restore
            board[row][col] = temp
            return result

        for word in words:
            for row in range(rows):
                for col in range(cols):
                    if dfs(row, col, word, 0):
                        found.append(word)
                        break  # Move to next word
                else:
                    continue
                break

        return found


# --- LeetCode Submission ---
class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        root = TrieNode()
        for word in words:
            node = root
            for c in word:
                if c not in node.children:
                    node.children[c] = TrieNode()
                node = node.children[c]
            node.word = word

        rows, cols = len(board), len(board[0])
        found = []

        def backtrack(r, c, parent):
            ch = board[r][c]
            node = parent.children.get(ch)
            if not node:
                return
            if node.word:
                found.append(node.word)
                node.word = None
            board[r][c] = '#'
            for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != '#' and board[nr][nc] in node.children:
                    backtrack(nr, nc, node)
            board[r][c] = ch
            if not node.children:
                del parent.children[ch]

        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root.children:
                    backtrack(r, c, root)
        return found
