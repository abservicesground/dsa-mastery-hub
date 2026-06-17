# Kth Largest Element in an Array

**LeetCode #215** | Medium | Array, Sorting, Heap (Priority Queue)

## Problem Statement

Given an integer array `nums` and an integer `k`, return the **kth largest** element in the array. Note that this is the kth largest in **sorted order**, not the kth *distinct* element. You must find a way to solve this without necessarily sorting the entire array.

**Constraints:**
- `1 <= k <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

---

## Examples

### Example 1

**Input:** `nums = [3, 2, 1, 5, 6, 4]`, `k = 2`
**Output:** `5`

**Trace:**
- Sorted in descending order: `[6, 5, 4, 3, 2, 1]`.
- The 1st largest is 6, the 2nd largest is 5.
- Return `5`.

### Example 2

**Input:** `nums = [3, 2, 3, 1, 2, 4, 5, 5, 6]`, `k = 4`
**Output:** `4`

**Trace:**
- Sorted in descending order: `[6, 5, 5, 4, 3, 3, 2, 2, 1]`.
- The 1st largest is 6, 2nd is 5, 3rd is 5, 4th is 4.
- Note that duplicates count separately — the two 5s occupy positions 2 and 3.
- Return `4`.

### Example 3

**Input:** `nums = [1]`, `k = 1`
**Output:** `1`

**Trace:**
- Only one element, and `k = 1`, so return the single element.

---

## Solutions

### Approach 1 — Sort

**Intuition**

The most straightforward approach: sort the entire array, then index directly into the kth-from-the-end position. After sorting in ascending order, the kth largest element sits at index `n - k`. This is simple to implement and easy to reason about, but it does more work than necessary — we sort all n elements even though we only need one.

**Algorithm**

1. Sort the array in ascending order.
2. Return the element at index `len(nums) - k` (the kth position from the end).

**Code**

```python
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums.sort()
        return nums[len(nums) - k]
```

**Complexity**

- **Time: O(n log n)** — Dominated by the sort. The index lookup is O(1).
- **Space: O(1)** — In-place sort uses no additional space (or O(n) if the sort implementation copies the array).

**When to use this approach**

- **Best when:** You need a quick, readable solution and n is moderate. Sorting is well-optimized in practice and has excellent constant factors.
- **Avoid when:** You need better than O(n log n) time, or the array is very large and k is small relative to n.

---

### Approach 2 — Max Heap

**Intuition**

Build a max heap from all n elements, then pop the largest element k times. The kth element popped is the answer. This avoids fully sorting the array — heapification is O(n), and each pop is O(log n), so the total is O(n + k log n). When k is much smaller than n, this is faster than a full sort.

Python's `heapq` module only provides a min heap, so we negate all values to simulate a max heap: pushing `-x` and popping gives us the largest original value first.

**Algorithm**

1. Negate every element in `nums` (to turn the min heap into a max heap).
2. Call `heapq.heapify(nums)` to build the heap in O(n).
3. Pop from the heap `k` times. The kth popped value (negated back) is the answer.

**Code**

```python
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Negate values to simulate max heap with Python's min heap
        nums = [-x for x in nums]
        heapq.heapify(nums)  # O(n) heapification

        for _ in range(k - 1):
            heapq.heappop(nums)  # discard the k-1 largest elements

        return -heapq.heappop(nums)  # the kth largest (negate back)
```

**Complexity**

- **Time: O(n + k log n)** — O(n) to build the heap, then O(log n) per pop for k pops.
- **Space: O(n)** — The negated copy of the array (or O(1) if you negate in place).

**When to use this approach**

- **Best when:** k is small relative to n (e.g., find the 3rd largest in a million elements). The heap avoids sorting the entire array.
- **Avoid when:** k is close to n — in that case, you're doing nearly as many pops as a full sort, with worse constant factors.

---

### Approach 3 — Min Heap of Size k

**Intuition**

Instead of heapifying all n elements, maintain a min heap of size k that holds the k largest elements seen so far. As you scan through the array, push each element onto the heap; whenever the heap exceeds size k, pop the smallest. After processing all elements, the heap root (the minimum of the k largest) is the kth largest element.

This approach is optimal when k is much smaller than n because the heap operations are O(log k) rather than O(log n).

**Algorithm**

1. Initialize a min heap with the first k elements of `nums`.
2. For each remaining element `num` in `nums`:
   - If `num` is greater than the heap root (`heap[0]`), push `num` and pop the root. This is equivalent to replacing the smallest of the k largest with a larger candidate.
3. After all elements are processed, the heap root is the kth largest element.

**Code**

```python
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Start with the first k elements as our initial heap
        min_heap = nums[:k]
        heapq.heapify(min_heap)  # O(k) heapification

        # Process remaining elements — only push if larger than current kth largest
        for num in nums[k:]:
            if num > min_heap[0]:
                heapq.heapreplace(min_heap, num)  # pop smallest, push new (O(log k))

        return min_heap[0]  # root of min heap = kth largest overall
```

**Complexity**

- **Time: O(n log k)** — Each of the n elements may trigger a heap operation of O(log k). When k is constant, this is effectively O(n).
- **Space: O(k)** — The heap stores exactly k elements.

**When to use this approach**

- **Best when:** k is much smaller than n, or when you need a streaming solution (elements arrive one at a time and you track the top-k). This is the most space-efficient heap approach.
- **Avoid when:** k is close to n — the log k advantage vanishes and a full sort may be simpler.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Sort | O(n log n) | O(1) | Simple implementation, moderate n |
| Max Heap | O(n + k log n) | O(n) | Small k, need top-k elements in order |
| Min Heap of size k | O(n log k) | O(k) | Small k, streaming data, memory-constrained |

---

## Key Takeaway

The "kth largest" problem illustrates a fundamental tradeoff: **sorting gives you everything but costs O(n log n), while heaps let you pay only for what you need**. A min heap of size k is the sweet spot — it tracks just enough information to answer the question, using O(k) space and O(n log k) time. This "maintain a window of the top k" pattern appears throughout problems involving order statistics, streaming data, and real-time ranking. In interviews, recognizing that you can use a size-k heap instead of sorting the entire array is a key insight.

---

## Related Problems

- **[347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/)** — Uses a similar min heap of size k to find the k most frequent elements.
- **[703. Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/)** — Streaming version of this problem; the min heap of size k approach maps directly.
- **[973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/)** — Another top-k selection problem solvable with a max heap of size k.
- **[692. Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/)** — Combines frequency counting with a heap-based top-k selection.
- **[378. Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/)** — Kth order statistic in a 2D setting, solvable with a min heap.
