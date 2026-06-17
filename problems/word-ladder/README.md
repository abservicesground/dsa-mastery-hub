# Word Ladder (LeetCode #127)

## Problem Statement

Given `beginWord`, `endWord`, and a word list, find the length of the shortest transformation sequence from beginWord to endWord, where each step changes exactly one letter and the intermediate word must be in the word list. Return 0 if no transformation is possible.

**Constraints:**
- 1 ≤ beginWord.length ≤ 10
- endWord.length == beginWord.length
- 1 ≤ wordList.length ≤ 5000
- All words have the same length and consist of lowercase English letters

## Examples

**Example 1:**
```
Input: beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]
Output: 5
hit → hot → dot → dog → cog
```

## Solutions

### Approach 1 — BFS

**Intuition**
Model as a graph: words are nodes, edges connect words differing by one letter. BFS from beginWord finds shortest path to endWord. Use wildcard patterns (e.g., "h*t") to efficiently find neighbors.

**Code**
```python
def ladderLength(self, beginWord, endWord, wordList):
    from collections import deque, defaultdict
    word_set = set(wordList)
    if endWord not in word_set: return 0
    queue = deque([(beginWord, 1)])
    visited = {beginWord}
    while queue:
        word, length = queue.popleft()
        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                next_word = word[:i] + c + word[i+1:]
                if next_word == endWord:
                    return length + 1
                if next_word in word_set and next_word not in visited:
                    visited.add(next_word)
                    queue.append((next_word, length + 1))
    return 0
```

**Complexity**
- Time: O(M² × N) where M = word length, N = word list size. Space: O(M × N).

**When to use this approach**
- Best when: standard BFS shortest path.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| BFS | O(M²·N) | O(M·N) | Shortest transformation |

## Key Takeaway

Word Ladder is BFS on an implicit graph. The key optimization is either using wildcard patterns to precompute adjacency, or iterating through 26 character substitutions per position. BFS guarantees shortest path in unweighted graphs.

## Related Problems

- [Number of Islands](../number-of-islands/) — #200 — BFS
- [Clone Graph](../clone-graph/) — #133
- [Rotting Oranges](../rotting-oranges/) — #994
