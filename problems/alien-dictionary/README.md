# Alien Dictionary (LeetCode #269)

## Problem Statement

Given a list of words sorted lexicographically by the rules of an alien language, derive the order of letters in that language. Return a string of the unique letters sorted in the alien language order. If no valid order exists, return "".

**Constraints:**
- 1 ≤ words.length ≤ 100
- 1 ≤ words[i].length ≤ 100
- words[i] consists of lowercase English letters

## Examples

**Example 1:**
```
Input: words = ["wrt","wrf","er","ett","rftt"]
Output: "wertf"
From "wrt","wrf" → t before f
From "wrf","er" → w before e
From "er","ett" → r before t
From "ett","rftt" → e before r
```

## Solutions

### Approach 1 — Topological Sort (BFS/Kahn's)

**Intuition**
Compare adjacent words to extract ordering constraints (edges in a DAG). Then topological sort the DAG. If we can't process all letters, there's a cycle (invalid order).

**Code**
```python
def alienOrder(self, words):
    from collections import defaultdict, deque
    adj = defaultdict(set)
    in_degree = {c: 0 for word in words for c in word}

    for i in range(len(words) - 1):
        w1, w2 = words[i], words[i + 1]
        min_len = min(len(w1), len(w2))
        if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
            return ""  # Invalid: prefix comes after longer word
        for j in range(min_len):
            if w1[j] != w2[j]:
                if w2[j] not in adj[w1[j]]:
                    adj[w1[j]].add(w2[j])
                    in_degree[w2[j]] += 1
                break

    queue = deque([c for c in in_degree if in_degree[c] == 0])
    result = []
    while queue:
        c = queue.popleft()
        result.append(c)
        for neighbor in adj[c]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    return "".join(result) if len(result) == len(in_degree) else ""
```

**Complexity**
- Time: O(C) where C = total characters across all words. Space: O(1) — at most 26 letters.

**When to use this approach**
- Best when: always — topological sort is the natural approach.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Topo Sort (BFS) | O(C) | O(1) | Only approach needed |

## Key Takeaway

The alien dictionary is a topological sort problem in disguise. The key step is extracting edges by comparing adjacent words character by character — the first differing character gives an ordering constraint. Edge case: if a longer word is a prefix of a shorter word that appears after it, the input is invalid.

## Related Problems

- [Course Schedule II](../course-schedule-ii/) — #210 — Topological sort
- [Course Schedule](../course-schedule/) — #207
