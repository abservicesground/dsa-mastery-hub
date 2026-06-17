# Add and Search Word - Data Structure Design (LeetCode #211)

## Problem Statement

Design a data structure that supports adding new words and finding if a string matches any previously added string. The search word can contain dots `'.'` where each dot can match any letter.

Implement the `WordDictionary` class with `addWord(word)` and `search(word)`.

**Constraints:**
- 1 ≤ word.length ≤ 25
- word in `addWord` consists of lowercase English letters
- word in `search` consists of lowercase English letters and `'.'`
- At most 10⁴ calls to `addWord` and `search`

## Examples

**Example 1:**
```
WordDictionary wd = new WordDictionary();
wd.addWord("bad");
wd.addWord("dad");
wd.addWord("mad");
wd.search("pad");   → false  (no word matches)
wd.search("bad");   → true   (exact match)
wd.search(".ad");   → true   (. matches 'b', 'd', or 'm')
wd.search("b..");   → true   (.. matches 'ad')
```

## Solutions

### Approach 1 — Trie with HashMap Children

**Intuition**
A trie naturally supports prefix-based operations. For exact characters, follow the specific child. For `.` wildcards, try all children via DFS — if any path leads to a match, return true.

**Algorithm**
1. `addWord`: standard trie insertion — create nodes as needed, mark end.
2. `search`: DFS from root. At each position:
   - If char is a letter, follow that child (or fail).
   - If char is `.`, try all children recursively.
   - At end of word, check `is_end`.

**Code**
```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word):
        def dfs(index, node):
            if index == len(word):
                return node.is_end
            char = word[index]
            if char == '.':
                for child in node.children.values():
                    if dfs(index + 1, child):
                        return True
                return False
            if char not in node.children:
                return False
            return dfs(index + 1, node.children[char])
        return dfs(0, self.root)
```

**Complexity**
- Time: `addWord` O(m) where m is word length. `search` O(m) for exact matches, O(26^m) worst case with all dots (but pruned heavily by trie structure in practice).
- Space: O(total characters stored across all words).

**When to use this approach**
- Best when: the standard approach. HashMap children are memory-efficient when the alphabet is sparse.
- Avoid when: you need slightly faster child lookup and memory isn't a concern (use array-based).

---

### Approach 2 — Trie with Array Children

**Intuition**
Same algorithm but uses a fixed-size array of 26 slots per node instead of a hashmap. Slightly faster child access (array index vs hash lookup) at the cost of more memory per node.

**Algorithm**
Same as Approach 1, but `children[ord(c) - ord('a')]` replaces `children[c]`.

**Code**
```python
class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.is_end = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word):
        node = self.root
        for char in word:
            idx = ord(char) - ord('a')
            if not node.children[idx]:
                node.children[idx] = TrieNode()
            node = node.children[idx]
        node.is_end = True

    def search(self, word):
        def dfs(index, node):
            if index == len(word):
                return node.is_end
            char = word[index]
            if char == '.':
                for child in node.children:
                    if child and dfs(index + 1, child):
                        return True
                return False
            idx = ord(char) - ord('a')
            if not node.children[idx]:
                return False
            return dfs(index + 1, node.children[idx])
        return dfs(0, self.root)
```

**Complexity**
- Time: Same as Approach 1.
- Space: O(26 × number of nodes) — each node allocates 26 slots.

**When to use this approach**
- Best when: you want faster constant-factor performance and the alphabet is dense.
- Avoid when: memory is tight — the hashmap approach allocates children on demand.

## Approach Comparison

| Approach | Time (search) | Space per Node | Best For |
|----------|---------------|----------------|----------|
| HashMap Children | O(m) to O(26^m) | O(used children) | Memory-efficient, sparse tries |
| Array Children | O(m) to O(26^m) | O(26) fixed | Faster lookups, dense tries |

## Key Takeaway

The trie + DFS combination handles wildcard matching elegantly: exact characters prune to one branch, dots fan out to all branches. The worst case (all dots) is exponential, but the trie structure prunes aggressively in practice. This pattern — "trie for prefix structure, DFS for flexible matching" — appears in word games, autocomplete with fuzzy matching, and regex-like search.

## Related Problems

- [Implement Trie](../implement-trie/) — #208 — Basic trie without wildcards
- [Word Search](../word-search/) — #79 — DFS on a grid with backtracking
- [Word Search II](../word-search-ii/) — #212 — Trie + grid DFS
- [Design Search Autocomplete System](https://leetcode.com/problems/design-search-autocomplete-system/) — #642
- [Prefix and Suffix Search](https://leetcode.com/problems/prefix-and-suffix-search/) — #745
