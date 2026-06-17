# Word Search II (LeetCode #212)

## Problem Statement

Given an m × n board of characters and a list of words, return all words that can be constructed from letters of sequentially adjacent cells (horizontally or vertically neighboring). The same cell may not be used more than once in a single word.

**Constraints:**
- m == board.length, n == board[i].length
- 1 ≤ m, n ≤ 12
- board[i][j] is a lowercase English letter
- 1 ≤ words.length ≤ 3 × 10⁴
- 1 ≤ words[i].length ≤ 10
- words[i] consists of lowercase English letters
- All words are unique

## Examples

**Example 1:**
```
Input: board = [["o","a","a","n"],
                ["e","t","a","e"],
                ["i","h","k","r"],
                ["i","f","l","v"]]
       words = ["oath","pea","eat","rain"]
Output: ["eat","oath"]

"oath": o(0,0)→a(0,1)→t(1,1)→h(2,1)
"eat":  e(1,3)→a(1,2)→t(1,1)
```

**Example 2:**
```
Input: board = [["a","b"],["c","d"]]
       words = ["abcb"]
Output: []

Can't reuse cells: a→b→c requires going back to b, but it's already used.
```

## Solutions

### Approach 1 — Trie + Backtracking

**Intuition**
Build a trie from all target words, then DFS from each cell on the board, walking the trie simultaneously. The trie lets us search for all words in a single traversal rather than repeating the grid DFS per word. Two key optimizations: (1) store the complete word at trie leaf nodes to avoid tracking the path, (2) prune empty trie branches after finding words.

**Algorithm**
1. Insert all words into a trie, storing the complete word at terminal nodes.
2. For each cell, if the character exists in the trie root's children, start backtracking.
3. During backtracking, walk the trie and grid simultaneously. If a trie node has a word, add it to results.
4. Mark cells visited with '#', restore after backtracking.
5. Prune empty trie branches to avoid redundant exploration.

**Code**
```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

def findWords(self, board, words):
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
```

**Complexity**
- Time: O(m × n × 4^L) where L is max word length — but trie pruning makes this much faster in practice.
- Space: O(sum of word lengths) for the trie.

**When to use this approach**
- Best when: searching for many words simultaneously — the trie amortizes the cost across all words.
- Avoid when: there's only one word to search (Word Search I is simpler).

---

### Approach 2 — Brute Force (Per-Word DFS)

**Intuition**
Run Word Search I (problem #79) independently for each word. Simple but redundant — the same grid cells are explored repeatedly for different words.

**Algorithm**
1. For each word, do a DFS from every cell checking if the word can be formed.
2. Collect all words that are found.

**Code**
```python
def findWords(self, board, words):
    rows, cols = len(board), len(board[0])
    found = []

    def dfs(r, c, word, idx):
        if idx == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[idx]:
            return False
        temp = board[r][c]
        board[r][c] = '#'
        result = any(dfs(r+dr, c+dc, word, idx+1) for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)])
        board[r][c] = temp
        return result

    for word in words:
        if any(dfs(r, c, word, 0) for r in range(rows) for c in range(cols)):
            found.append(word)
    return found
```

**Complexity**
- Time: O(W × m × n × 4^L) where W is number of words — multiplied by W compared to the trie approach.
- Space: O(L) for recursion stack.

**When to use this approach**
- Best when: the word list is very small (1–2 words) and trie overhead isn't justified.
- Avoid when: the word list is large — this approach does redundant grid traversals.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Trie + Backtracking | O(m·n·4^L) | O(sum of word lengths) | Large word lists, the standard solution |
| Per-Word DFS | O(W·m·n·4^L) | O(L) | Tiny word lists (1–2 words) |

## Key Takeaway

The trie transforms a "search for each word separately" problem into "search for all words simultaneously." By walking the trie alongside the grid DFS, we share prefix exploration across words and prune impossible paths early. The trie branch pruning optimization (deleting empty branches after finding words) is critical for passing time limits on large inputs.

## Related Problems

- [Word Search](../word-search/) — #79 — Single-word version
- [Implement Trie](../implement-trie/) — #208 — Trie basics
- [Add and Search Word](../add-and-search-word/) — #211 — Trie with wildcards
- [Longest Word in Dictionary](https://leetcode.com/problems/longest-word-in-dictionary/) — #720
- [Maximum XOR of Two Numbers in an Array](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/) — #421
