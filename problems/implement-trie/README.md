# Implement Trie (Prefix Tree)

**LeetCode #208** | Medium | Trie / Design

## Problem Statement

Design and implement a trie (prefix tree) data structure that supports the following operations:

- **`insert(word)`** — Inserts the string `word` into the trie.
- **`search(word)`** — Returns `True` if the string `word` is in the trie (i.e., was inserted before), and `False` otherwise.
- **`startsWith(prefix)`** — Returns `True` if there is any previously inserted string that has the prefix `prefix`, and `False` otherwise.

**Constraints:**
- `1 <= word.length, prefix.length <= 2000`
- `word` and `prefix` consist only of lowercase English letters.
- At most `3 * 10^4` total calls will be made to `insert`, `search`, and `startsWith`.

---

## Examples

### Example 1

**Input:**
```
["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
[[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]
```
**Output:** `[null, null, True, False, True, null, True]`

**Trace:**
```
Operation           Trie State (nested dict view)                      Return
─────────           ──────────────────────────────                     ──────
Trie()              {}                                                  null
insert("apple")     {'a': {'p': {'p': {'l': {'e': {'.': True}}}}}}      null
search("apple")     Walk a->p->p->l->e, '.' found at end               True
search("app")       Walk a->p->p, no '.' at this node                  False
startsWith("app")   Walk a->p->p, node exists                          True
insert("app")       {'a': {'p': {'p': {'.': True,                      null
                         'l': {'e': {'.': True}}}}}}
search("app")       Walk a->p->p, '.' found at end                     True
```

### Example 2

**Input:**
```
["Trie", "insert", "insert", "search", "startsWith", "startsWith", "search"]
[[], ["car"], ["card"], ["car"], ["car"], ["cab"], ["card"]]
```
**Output:** `[null, null, null, True, True, False, True]`

**Trace:**
```
Operation            Trie State                                         Return
─────────            ──────────                                         ──────
Trie()               {}                                                 null
insert("car")        {'c': {'a': {'r': {'.': True}}}}                   null
insert("card")       {'c': {'a': {'r': {'.': True,                      null
                          'd': {'.': True}}}}}
search("car")        Walk c->a->r, '.' found                           True
startsWith("car")    Walk c->a->r, node exists                         True
startsWith("cab")    Walk c->a, no 'b' child                           False
search("card")       Walk c->a->r->d, '.' found                        True
```

---

## Solutions

### Approach 1 -- HashMap-based Trie (Nested Dictionaries)

**Intuition**

A trie stores strings character by character along a tree of nodes, where each edge corresponds to a letter. The simplest way to represent this in Python is with nested dictionaries: each dictionary maps a character to a child dictionary. To mark the end of a complete word, we store a special sentinel key (`.`) at the terminal node. This avoids defining any class and leverages Python's built-in dict for fast O(1) child lookups.

**Algorithm**

1. **Insert:** Start at the root dictionary. For each character in `word`, if the character key does not exist, create a new empty dictionary for it. Move into the child dictionary. After processing all characters, set `'.'` to `True` to mark a complete word.
2. **Search:** Start at the root. For each character in `word`, if the character key is missing, return `False` immediately. After walking all characters, return whether `'.'` exists in the current node.
3. **StartsWith:** Identical to search, but after successfully walking all prefix characters, return `True` without checking for the end marker.

**Code**

```python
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
```

**Complexity**

- **Time: O(n) per operation** — Each of `insert`, `search`, and `startsWith` iterates through the characters of the input string exactly once, where `n` is the length of the word or prefix. Dictionary lookup and insertion are O(1) per character.
- **Space: O(T)** — Where `T` is the total number of characters across all inserted words. In the worst case (no shared prefixes), every character creates a new dictionary node.

**When to use this approach**

- **Best when:** You want minimal code with no class boilerplate, or you are working in an interview and want the fastest implementation. Python dicts provide clean, readable trie logic.
- **Avoid when:** Memory overhead matters. Each dict node carries significant overhead compared to a fixed-size array or a purpose-built node class.

---

### Approach 2 -- TrieNode Class-based Trie

**Intuition**

Instead of nesting anonymous dictionaries, define an explicit `TrieNode` class. Each node holds a `children` dictionary mapping characters to child `TrieNode` instances, plus a boolean `is_end` flag that marks whether a complete word terminates at this node. This is more structured, easier to extend (e.g., adding word counts, deletion, or auto-complete), and mirrors how tries are typically taught in data structures courses.

**Algorithm**

1. **TrieNode:** Each node stores `children` (a dict of char -> TrieNode) and `is_end` (boolean, default `False`).
2. **Insert:** Walk from the root. For each character, create a new `TrieNode` child if one does not exist. After processing all characters, set the current node's `is_end = True`.
3. **Search:** Walk from the root. If any character is missing from `children`, return `False`. After walking all characters, return `node.is_end`.
4. **StartsWith:** Walk from the root. If any character is missing, return `False`. After walking all characters, return `True`.

**Code**

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True
```

**Complexity**

- **Time: O(n) per operation** — Same as Approach 1. Each operation walks the input string once, and each step does an O(1) dictionary lookup.
- **Space: O(T)** — Same as Approach 1. One `TrieNode` object per unique character position across all inserted words.

**When to use this approach**

- **Best when:** You need to extend the trie later (deletion, counting prefixes, wildcard search, auto-complete suggestions). The explicit node structure makes these additions straightforward.
- **Avoid when:** You want the absolute shortest code for a quick interview solution.

---

## Approach Comparison

| Approach | Time (per op) | Space | Code Length | Extensibility | Best For |
|---|---|---|---|---|---|
| HashMap (nested dicts) | O(n) | O(T) | Minimal | Low | Quick interview solutions |
| TrieNode class-based | O(n) | O(T) | Moderate | High | Production code, follow-ups |

Where `n` = length of word/prefix, `T` = total characters inserted.

---

## Key Takeaway

A prefix tree (trie) stores strings character by character along tree edges, making it possible to answer prefix queries in O(n) time where `n` is the prefix length -- independent of how many words are stored. This is the critical advantage over a hash set: a hash set can check if a complete word exists in O(n), but answering "does any stored word start with this prefix?" requires checking every stored word (O(k * m) where `k` is the number of words and `m` is their average length). Use a trie when you need prefix-based operations (autocomplete, spell checking, prefix counting, longest common prefix). Use a hash map or hash set when you only need exact-match lookups and memory efficiency matters more.

---

## Related Problems

- **[211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/)** -- Extends trie search with wildcard `.` matching, requiring DFS through all children at wildcard positions.
- **[212. Word Search II](https://leetcode.com/problems/word-search-ii/)** -- Uses a trie to efficiently search for multiple words simultaneously on a board (trie + backtracking).
- **[648. Replace Words](https://leetcode.com/problems/replace-words/)** -- Find the shortest root prefix for each word in a sentence; a trie makes prefix lookup O(n).
- **[677. Map Sum Pairs](https://leetcode.com/problems/map-sum-pairs/)** -- Trie where each node stores a value, and prefix queries return the sum of all matching values.
- **[14. Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/)** -- Can be solved with a trie by walking until the tree branches or a word ends.
