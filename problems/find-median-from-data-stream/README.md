# Find Median from Data Stream (LeetCode #295)

## Problem Statement

The median is the middle value in an ordered integer list. If the list size is even, the median is the average of the two middle values.

Implement the `MedianFinder` class with `addNum(num)` to add an integer from the data stream, and `findMedian()` to return the median of all elements so far.

**Constraints:**
- -10⁵ ≤ num ≤ 10⁵
- At most 5 × 10⁴ calls to `addNum` and `findMedian`
- There will be at least one element before `findMedian` is called

## Examples

**Example 1:**
```
MedianFinder mf = new MedianFinder();
mf.addNum(1);    → max_heap: [-1], min_heap: []
mf.addNum(2);    → max_heap: [-1], min_heap: [2]
mf.findMedian(); → (1 + 2) / 2 = 1.5
mf.addNum(3);    → max_heap: [-1, -2], min_heap: [3] → rebalance → max_heap: [-2], min_heap: [3]
                   wait, let me retrace...
                   Actually: add 3 to max_heap → [-3,-1], min_heap: [2]
                   -max_heap[0]=3 > min_heap[0]=2, so move 3 to min_heap
                   max_heap: [-1], min_heap: [2,3]
                   min_heap larger, move 2 to max_heap
                   max_heap: [-2,-1], min_heap: [3]
                   Hmm, rebalance: len(max_heap)=2, len(min_heap)=1, diff=1, OK.
mf.findMedian(); → -max_heap[0] = 2. Median = 2.
```

**Example 2:**
```
addNum(5), addNum(3), addNum(8), addNum(1)
Sorted: [1, 3, 5, 8]
Median = (3 + 5) / 2 = 4.0

Two heaps state:
max_heap (left half): [-3, -1]   → represents [3, 1], max = 3
min_heap (right half): [5, 8]    → represents [5, 8], min = 5
Median = (3 + 5) / 2 = 4.0 ✓
```

## Solutions

### Approach 1 — Two Heaps

**Intuition**
Split the stream into two halves: a max-heap for the smaller half and a min-heap for the larger half. The median is either the max-heap's top (odd count) or the average of both tops (even count). The key invariant: max-heap's size equals min-heap's size or is one larger, and every element in the max-heap ≤ every element in the min-heap.

**Algorithm**
1. Push to max-heap (negate for Python's min-heap).
2. If max-heap's top > min-heap's top, move max-heap's top to min-heap.
3. Rebalance sizes: max-heap can be at most 1 larger.
4. `findMedian`: if sizes differ, return max-heap top; otherwise average both tops.

**Code**
```python
import heapq

class MedianFinder:
    def __init__(self):
        self.max_heap = []  # Negated values (left half)
        self.min_heap = []  # Right half

    def addNum(self, num):
        heapq.heappush(self.max_heap, -num)
        if self.max_heap and self.min_heap and -self.max_heap[0] > self.min_heap[0]:
            heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))
        if len(self.max_heap) > len(self.min_heap) + 1:
            heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))
        elif len(self.min_heap) > len(self.max_heap):
            heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))

    def findMedian(self):
        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        return (-self.max_heap[0] + self.min_heap[0]) / 2.0
```

**Complexity**
- Time: `addNum` O(log n), `findMedian` O(1).
- Space: O(n) for storing all elements.

**When to use this approach**
- Best when: the standard solution. O(1) median retrieval with O(log n) insertion.
- Avoid when: you need indexed access to arbitrary positions (use a balanced BST / sorted list).

---

### Approach 2 — Sorted List (Balanced BST)

**Intuition**
Maintain a sorted container. Insertion is O(log n) with a balanced BST (Python's `sortedcontainers.SortedList`). Median is O(1) by indexing into the middle.

**Algorithm**
1. `addNum`: insert into sorted list — O(log n).
2. `findMedian`: index into the middle of the sorted list.

**Code**
```python
from sortedcontainers import SortedList

class MedianFinder:
    def __init__(self):
        self.sorted_nums = SortedList()

    def addNum(self, num):
        self.sorted_nums.add(num)

    def findMedian(self):
        n = len(self.sorted_nums)
        mid = n // 2
        if n % 2 == 1:
            return self.sorted_nums[mid]
        return (self.sorted_nums[mid - 1] + self.sorted_nums[mid]) / 2.0
```

**Complexity**
- Time: `addNum` O(log n), `findMedian` O(1).
- Space: O(n).

**When to use this approach**
- Best when: you want simpler code and `SortedList` is available. Also supports queries like "what's the k-th smallest?" for free.
- Avoid when: the interviewer expects the two-heap approach, or `sortedcontainers` isn't available.

## Approach Comparison

| Approach | addNum | findMedian | Best For |
|----------|--------|------------|----------|
| Two Heaps | O(log n) | O(1) | Interview standard, no imports |
| Sorted List | O(log n) | O(1) | Simpler code, richer queries |

## Key Takeaway

The two-heap pattern — max-heap for the left half, min-heap for the right half — is a fundamental technique for maintaining running order statistics. The median sits at the boundary between the two heaps. This pattern generalizes: for the k-th smallest, adjust the heap sizes so the max-heap holds exactly k elements.

## Related Problems

- [Sliding Window Median](https://leetcode.com/problems/sliding-window-median/) — #480 — Two heaps with lazy deletion
- [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) — #703
- [Kth Largest Element in an Array](../kth-largest-element-in-an-array/) — #215
- [IPO](https://leetcode.com/problems/ipo/) — #502 — Two-heap scheduling
- [Merge k Sorted Lists](../merge-k-sorted-lists/) — #23 — Heap fundamentals
