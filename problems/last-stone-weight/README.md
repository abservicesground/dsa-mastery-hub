# Last Stone Weight (LeetCode #1046)

## Problem Statement

You are given an array of integers `stones` where `stones[i]` is the weight of the i-th stone. On each turn, choose the two heaviest stones and smash them. If they have equal weight, both are destroyed. If not, the lighter one is destroyed and the heavier one loses weight equal to the lighter one. Return the weight of the last remaining stone, or 0 if no stones remain.

**Constraints:**
- 1 ≤ stones.length ≤ 30
- 1 ≤ stones[i] ≤ 1000

## Examples

**Example 1:**
```
Input: stones = [2,7,4,1,8,1]
Output: 1

Smash 8 and 7 → 1 remains. stones = [2,4,1,1,1]
Smash 4 and 2 → 2 remains. stones = [1,1,2,1]
Smash 2 and 1 → 1 remains. stones = [1,1,1]
Smash 1 and 1 → destroyed. stones = [1]
Return 1.
```

## Solutions

### Approach 1 — Max Heap

**Intuition**
We need to repeatedly extract the two largest elements. A max-heap supports this in O(log n) per extraction. Python's heapq is a min-heap, so we negate values.

**Algorithm**
1. Negate all values and heapify.
2. While heap has 2+ stones, pop two largest, push difference if non-zero.
3. Return remaining stone (or 0).

**Code**
```python
def lastStoneWeight(self, stones):
    max_heap = [-s for s in stones]
    heapq.heapify(max_heap)
    while len(max_heap) > 1:
        first = -heapq.heappop(max_heap)
        second = -heapq.heappop(max_heap)
        if first != second:
            heapq.heappush(max_heap, -(first - second))
    return -max_heap[0] if max_heap else 0
```

**Complexity**
- Time: O(n log n) — at most n rounds, each with O(log n) heap operations.
- Space: O(n) — heap storage.

**When to use this approach**
- Best when: this is the intended approach. Max-heap gives efficient repeated extraction of the maximum.
- Avoid when: n is tiny (≤30 here) — sorting each round works fine too.

---

### Approach 2 — Sort Each Iteration

**Intuition**
Sort, pop the two largest, push the difference if non-zero. Simple but inefficient for large n.

**Algorithm**
1. Sort stones.
2. Pop last two, compute difference, push back if non-zero.
3. Repeat until ≤1 stone remains.

**Code**
```python
def lastStoneWeight(self, stones):
    while len(stones) > 1:
        stones.sort()
        first, second = stones.pop(), stones.pop()
        if first != second:
            stones.append(first - second)
    return stones[0] if stones else 0
```

**Complexity**
- Time: O(n² log n) — up to n rounds of sorting.
- Space: O(1) — in-place.

**When to use this approach**
- Best when: n is very small (like this problem's n ≤ 30).
- Avoid when: n is large — the heap approach is significantly faster.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Max Heap | O(n log n) | O(n) | Standard, scalable |
| Sort Each Round | O(n² log n) | O(1) | Tiny inputs, simplest logic |

## Key Takeaway

"Repeatedly extract the max" is the canonical use case for a max-heap. Python's heapq only provides min-heap, so the standard trick is negating values. This problem is a gentle introduction to heap operations before tackling harder heap problems like Find Median from Data Stream.

## Related Problems

- [Last Stone Weight II](https://leetcode.com/problems/last-stone-weight-ii/) — #1049 — DP variant
- [Kth Largest Element in an Array](../kth-largest-element-in-an-array/) — #215
- [Top K Frequent Elements](../top-k-frequent-elements/) — #347
- [K Closest Points to Origin](../k-closest-points-to-origin/) — #973
- [Find Median from Data Stream](../find-median-from-data-stream/) — #295
