"""
Implement Trie (Prefix Tree) — LeetCode #208 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: a minimal HashMap-based trie using
nested dictionaries, and a structured TrieNode class-based trie.
"""


# ==============================================================================
# Approach 1: HashMap-based Trie (Nested Dictionaries)
# ==============================================================================
# Time:  O(n) per operation — walks the input string once, O(1) dict ops per char
# Space: O(T)               — T = total characters across all inserted words

class HashMapTrie:
    def __init__(self):
        self.root = {}  # each node is a dict: char -> child dict

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node:
                node[char] = {}  # create child node for this character
            node = node[char]   # descend into child
        node['.'] = True        # mark end of complete word with sentinel key

    def search(self, word: str) -> bool:
        node = self.root
        for char in word:
            if char not in node:
                return False    # character not in trie — word was never inserted
            node = node[char]
        return '.' in node      # word exists only if end marker is present

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for char in prefix:
            if char not in node:
                return False    # prefix path does not exist in trie
            node = node[char]
        return True             # all prefix characters found — some word starts with this


# ==============================================================================
# Approach 2: TrieNode Class-based Trie
# ==============================================================================
# Time:  O(n) per operation — same traversal as Approach 1
# Space: O(T)               — one TrieNode per unique character position

class TrieNode:
    """A single node in the trie, holding children and an end-of-word flag."""
    def __init__(self):
        self.children = {}     # char -> TrieNode
        self.is_end = False    # True if a complete word ends at this node


class TrieNodeBasedTrie:
    def __init__(self):
        self.root = TrieNode()  # empty root node

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()  # allocate new node for unseen char
            node = node.children[char]             # move to child node
        node.is_end = True                         # mark this node as a complete word

    def search(self, word: str) -> bool:
        node = self.root
        for char in word:
            if char not in node.children:
                return False          # word path broken — not in trie
            node = node.children[char]
        return node.is_end            # True only if a complete word ends here

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False          # prefix path does not exist
            node = node.children[char]
        return True                   # prefix found — at least one word has this prefix


# ==============================================================================
# LeetCode submission (uses the HashMap-based approach for brevity)
# ==============================================================================

class Trie:
    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]
        node['.'] = True

    def search(self, word: str) -> bool:
        node = self.root
        for char in word:
            if char not in node:
                return False
            node = node[char]
        return '.' in node

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for char in prefix:
            if char not in node:
                return False
            node = node[char]
        return True
