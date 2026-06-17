# Maximum Frequency Stack (LeetCode #895)

## Problem Statement

Design a stack-like data structure that pushes elements and pops the most frequent element. If there's a tie, pop the most recently pushed one.

## Solutions

### Approach 1 — Frequency Map + Stack of Stacks

**Intuition**
Track frequency of each element. Maintain a map from frequency → stack of elements with that frequency. On push, increment frequency and add to the appropriate frequency stack. On pop, take from the highest frequency stack and decrement.

**Code**
```python
from collections import defaultdict

class FreqStack:
    def __init__(self):
        self.freq = defaultdict(int)
        self.group = defaultdict(list)
        self.max_freq = 0

    def push(self, val):
        self.freq[val] += 1
        f = self.freq[val]
        self.max_freq = max(self.max_freq, f)
        self.group[f].append(val)

    def pop(self):
        val = self.group[self.max_freq].pop()
        self.freq[val] -= 1
        if not self.group[self.max_freq]:
            self.max_freq -= 1
        return val
```

**Complexity**
- Time: O(1) push and pop. Space: O(n).

## Key Takeaway

The "stack of stacks" indexed by frequency is the key insight. Each frequency level acts as its own stack, so ties break by recency naturally (LIFO within each frequency level).

## Related Problems

- [Top K Frequent Elements](../top-k-frequent-elements/) — #347
- [Min Stack](../min-stack/) — #155
- [LRU Cache](../lru-cache/) — #146
