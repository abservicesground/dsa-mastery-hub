# LRU Cache (LeetCode #146)

## Problem Statement

Design a data structure that follows the Least Recently Used (LRU) eviction policy. It should support `get(key)` and `put(key, value)` in O(1) time. When the cache exceeds capacity, evict the least recently used key.

**Constraints:**
- 1 ≤ capacity ≤ 3000
- 0 ≤ key ≤ 10⁴
- 0 ≤ value ≤ 10⁵
- At most 2 × 10⁵ calls

## Examples

**Example 1:**
```
LRUCache(2)
put(1,1) → cache: {1=1}
put(2,2) → cache: {1=1, 2=2}
get(1)   → 1, cache: {2=2, 1=1}
put(3,3) → evicts 2, cache: {1=1, 3=3}
get(2)   → -1
```

## Solutions

### Approach 1 — Doubly Linked List + Hash Map

**Intuition**
Hash map gives O(1) lookup. Doubly linked list maintains usage order — most recent at the tail, least recent at the head. On access, move node to tail. On eviction, remove from head.

**Code**
```python
class Node:
    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.cache = {}
        self.head, self.tail = Node(), Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_tail(self, node):
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key):
        if key not in self.cache: return -1
        node = self.cache[key]
        self._remove(node)
        self._add_to_tail(node)
        return node.val

    def put(self, key, value):
        if key in self.cache:
            self._remove(self.cache[key])
        node = Node(key, value)
        self._add_to_tail(node)
        self.cache[key] = node
        if len(self.cache) > self.cap:
            lru = self.head.next
            self._remove(lru)
            del self.cache[lru.key]
```

**Complexity**
- Time: O(1) for both get and put. Space: O(capacity).

**When to use this approach**
- Best when: always — meets the O(1) requirement.

---

### Approach 2 — OrderedDict (Python)

**Intuition**
Python's OrderedDict maintains insertion order and supports `move_to_end()`. This gives O(1) operations with cleaner code.

**Code**
```python
from collections import OrderedDict
class LRUCache:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.cap = capacity

    def get(self, key):
        if key not in self.cache: return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.cap:
            self.cache.popitem(last=False)
```

**Complexity**
- Time: O(1). Space: O(capacity).

**When to use this approach**
- Best when: Python allowed; cleaner interview answer.
- Avoid when: interviewer wants manual implementation.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| DLL + HashMap | O(1) | O(cap) | Understanding internals |
| OrderedDict | O(1) | O(cap) | Clean Python |

## Key Takeaway

LRU Cache combines two data structures: a hash map for O(1) key lookup and a doubly linked list for O(1) order maintenance. The sentinel nodes (dummy head/tail) eliminate edge cases. This is one of the most frequently asked design problems in interviews.

## Related Problems

- [Design Linked List](../design-linked-list/) — #707
- [Min Stack](../min-stack/) — #155 — Data structure design
