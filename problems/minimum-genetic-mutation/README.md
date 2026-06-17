# Minimum Genetic Mutation (LeetCode #433)

## Problem Statement

A gene string is 8 characters from "ACGT". Given start, end, and a bank of valid mutations, find the minimum mutations needed to go from start to end. Each mutation changes exactly one character and must be in the bank.

## Solutions

### Approach 1 — BFS

**Code**
```python
def minMutation(self, startGene, endGene, bank):
    from collections import deque
    bank_set = set(bank)
    if endGene not in bank_set: return -1
    queue = deque([(startGene, 0)])
    visited = {startGene}
    while queue:
        gene, mutations = queue.popleft()
        for i in range(8):
            for c in 'ACGT':
                next_gene = gene[:i] + c + gene[i+1:]
                if next_gene == endGene: return mutations + 1
                if next_gene in bank_set and next_gene not in visited:
                    visited.add(next_gene)
                    queue.append((next_gene, mutations + 1))
    return -1
```

**Complexity**
- Time: O(B × 8 × 4). Space: O(B).

## Related Problems
- [Word Ladder](../word-ladder/) — #127 — Same pattern
