# K Closest Points to Origin (LeetCode #973)

## Problem Statement

Given an array of `points` where `points[i] = [x_i, y_i]` represents a point on the X-Y plane and an integer `k`, return the `k` closest points to the origin (0, 0). Distance is Euclidean distance. The answer is guaranteed to be unique (except for order). You may return the answer in any order.

**Constraints:**
- 1 ≤ k ≤ points.length ≤ 10⁴
- -10⁴ ≤ x_i, y_i ≤ 10⁴

## Examples

**Example 1:**
```
Input: points = [[1,3],[-2,2]], k = 1
Output: [[-2,2]]

Distance of [1,3] = √(1+9) = √10
Distance of [-2,2] = √(4+4) = √8
[-2,2] is closer.
```

**Example 2:**
```
Input: points = [[3,3],[5,-1],[-2,4]], k = 2
Output: [[3,3],[-2,4]]
```

## Solutions

### Approach 1 — Sort

**Intuition**
Sort all points by distance to origin, return the first k. We compare x²+y² instead of √(x²+y²) to avoid floating-point operations — the ordering is preserved.

**Algorithm**
1. Sort points by x² + y².
2. Return the first k points.

**Code**
```python
def kClosest(self, points, k):
    points.sort(key=lambda p: p[0]**2 + p[1]**2)
    return points[:k]
```

**Complexity**
- Time: O(n log n) — dominated by sorting.
- Space: O(n) — Timsort uses O(n) auxiliary space.

**When to use this approach**
- Best when: simplicity is priority. One-liner solution.
- Avoid when: k << n and you want better than O(n log n).

---

### Approach 2 — Min Heap

**Intuition**
Heapify all points by distance in O(n), then extract the k smallest in O(k log n). Better than sorting when k is much smaller than n.

**Algorithm**
1. Build a min-heap of (distance², point) pairs.
2. Pop k elements from the heap.

**Code**
```python
def kClosest(self, points, k):
    heap = [(p[0]**2 + p[1]**2, p) for p in points]
    heapq.heapify(heap)
    return [heapq.heappop(heap)[1] for _ in range(k)]
```

**Complexity**
- Time: O(n + k log n) — heapify is O(n), each pop is O(log n).
- Space: O(n) — heap stores all points.

**When to use this approach**
- Best when: k << n (extracting few elements from many).
- Avoid when: k ≈ n (sorting is simpler with similar performance).

---

### Approach 3 — Max Heap of Size k

**Intuition**
Maintain a max-heap of size k. For each point, if it's closer than the farthest point in the heap, replace it. At the end, the heap contains the k closest points.

**Algorithm**
1. For each point, push to heap if size < k, or replace root if closer.
2. Return heap contents.

**Code**
```python
def kClosest(self, points, k):
    max_heap = []
    for x, y in points:
        dist = -(x**2 + y**2)
        if len(max_heap) < k:
            heapq.heappush(max_heap, (dist, [x, y]))
        elif dist > max_heap[0][0]:
            heapq.heapreplace(max_heap, (dist, [x, y]))
    return [p for _, p in max_heap]
```

**Complexity**
- Time: O(n log k) — each of n elements may trigger a heap operation of O(log k).
- Space: O(k) — heap stores exactly k elements.

**When to use this approach**
- Best when: k << n and memory is constrained. Only O(k) space.
- Avoid when: sorting is simpler and memory isn't a concern.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Sort | O(n log n) | O(n) | Simplest code |
| Min Heap | O(n + k log n) | O(n) | k << n, fast extraction |
| Max Heap size k | O(n log k) | O(k) | k << n, memory-constrained |

## Key Takeaway

"Find k closest/smallest/largest" is a classic selection problem. Sorting is the simplest approach. A heap of size k is optimal when k << n — it processes elements in a streaming fashion using only O(k) memory. The quickselect algorithm (not shown) can solve this in O(n) average time but O(n²) worst case.

## Related Problems

- [Kth Largest Element in an Array](../kth-largest-element-in-an-array/) — #215
- [Top K Frequent Elements](../top-k-frequent-elements/) — #347
- [Find Median from Data Stream](../find-median-from-data-stream/) — #295
- [Kth Smallest Element in a BST](../kth-smallest-element-in-a-bst/) — #230
- [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) — #1046
