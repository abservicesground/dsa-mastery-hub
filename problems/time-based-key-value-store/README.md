# Time Based Key-Value Store (LeetCode #981)

## Problem Statement

Design a key-value store that stores multiple values for the same key at different timestamps, and returns the value at the largest timestamp ≤ the given timestamp.

**Constraints:**
- 1 ≤ key.length, value.length ≤ 100
- 1 ≤ timestamp ≤ 10⁷
- All set timestamps are strictly increasing for the same key
- At most 2 × 10⁵ calls

## Examples

**Example 1:**
```
set("foo", "bar", 1)
get("foo", 1) → "bar"
get("foo", 3) → "bar"
set("foo", "bar2", 4)
get("foo", 4) → "bar2"
get("foo", 5) → "bar2"
```

## Solutions

### Approach 1 — HashMap + Binary Search

**Intuition**
Store (timestamp, value) pairs in a list per key. Since timestamps are strictly increasing, the list is sorted. Use binary search to find the largest timestamp ≤ query timestamp.

**Code**
```python
from collections import defaultdict
import bisect

class TimeMap:
    def __init__(self):
        self.store = defaultdict(list)

    def set(self, key, value, timestamp):
        self.store[key].append((timestamp, value))

    def get(self, key, timestamp):
        if key not in self.store: return ""
        values = self.store[key]
        idx = bisect.bisect_right(values, (timestamp, chr(127))) - 1
        return values[idx][1] if idx >= 0 else ""
```

**Complexity**
- Time: O(1) set, O(log n) get. Space: O(n).

**When to use this approach**
- Best when: always — leverages sorted timestamps.

## Approach Comparison

| Approach | Time (get) | Space | Best For |
|----------|-----------|-------|----------|
| HashMap + Binary Search | O(log n) | O(n) | Only approach needed |

## Key Takeaway

When timestamps are naturally ordered (monotonically increasing inserts), binary search is the optimal lookup strategy. The `bisect_right` with a sentinel max value finds the floor entry cleanly.

## Related Problems

- [Binary Search](../binary-search/) — #704
- [Search in Rotated Sorted Array](../search-in-rotated-sorted-array/) — #33
- [LRU Cache](../lru-cache/) — #146 — Design
