# ============================================================
# Problem: Add and Search Word (LeetCode #211)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Trie with DFS Search ---
# Time: addWord O(m), search O(26^m) worst case, O(m) typical
# Space: O(total characters across all words)
class TrieNode:
    def __init__(self):
        self.children = {}       # char → TrieNode
        self.is_end = False      # True if a word ends here


class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        """Insert word into trie — standard trie insertion."""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word: str) -> bool:
        """Search with '.' wildcard support using DFS."""
        def dfs(index: int, node: TrieNode) -> bool:
            if index == len(word):
                return node.is_end

            char = word[index]
            if char == '.':
                # Wildcard: try all children
                for child in node.children.values():
                    if dfs(index + 1, child):
                        return True
                return False
            else:
                # Exact match: follow the specific child
                if char not in node.children:
                    return False
                return dfs(index + 1, node.children[char])

        return dfs(0, self.root)


# --- Approach 2: Trie with Array Children ---
# Time: same as above | Space: uses fixed-size arrays (26 slots per node)
class TrieNodeArray:
    def __init__(self):
        self.children = [None] * 26  # Fixed-size array for a-z
        self.is_end = False


class WordDictionaryArray:
    def __init__(self):
        self.root = TrieNodeArray()

    def addWord(self, word: str) -> None:
        node = self.root
        for char in word:
            idx = ord(char) - ord('a')
            if node.children[idx] is None:
                node.children[idx] = TrieNodeArray()
            node = node.children[idx]
        node.is_end = True

    def search(self, word: str) -> bool:
        def dfs(index, node):
            if index == len(word):
                return node.is_end
            char = word[index]
            if char == '.':
                # Try all non-None children
                for child in node.children:
                    if child and dfs(index + 1, child):
                        return True
                return False
            else:
                idx = ord(char) - ord('a')
                if node.children[idx] is None:
                    return False
                return dfs(index + 1, node.children[idx])
        return dfs(0, self.root)
