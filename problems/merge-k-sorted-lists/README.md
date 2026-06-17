# Merge k Sorted Lists

**LeetCode #23** | Hard | Linked List, Divide and Conquer, Heap (Priority Queue), Merge Sort

## Problem Statement

Given an array `lists` of `k` linked lists, where each linked list is sorted in ascending order, merge all the linked lists into one sorted linked list and return it.

**Constraints:**
- `k == lists.length`
- `0 <= k <= 10^4`
- `0 <= lists[i].length <= 500`
- `-10^4 <= Node.val <= 10^4`
- `lists[i]` is sorted in **ascending** order.
- The total number of nodes across all lists will not exceed `10^4`.

---

## Examples

### Example 1

**Input:** `lists = [[1, 4, 5], [1, 3, 4], [2, 6]]`
**Output:** `[1, 1, 2, 3, 4, 4, 5, 6]`

**Trace (Min Heap):**
- Initialize heap with each list's head: `[(1, 0, node), (1, 1, node), (2, 2, node)]`. The middle element is the list index, used as a tiebreaker so we never compare `ListNode` objects.
- Pop `(1, 0, node)` from list 0. Merged: `[1]`. Push list 0's next node `(4, 0, node)`. Heap: `[(1, 1, node), (2, 2, node), (4, 0, node)]`.
- Pop `(1, 1, node)` from list 1. Merged: `[1, 1]`. Push `(3, 1, node)`. Heap: `[(2, 2, node), (3, 1, node), (4, 0, node)]`.
- Pop `(2, 2, node)` from list 2. Merged: `[1, 1, 2]`. Push `(6, 2, node)`. Heap: `[(3, 1, node), (4, 0, node), (6, 2, node)]`.
- Pop `(3, 1, node)` from list 1. Merged: `[1, 1, 2, 3]`. Push `(4, 1, node)`. Heap: `[(4, 0, node), (4, 1, node), (6, 2, node)]`.
- Pop `(4, 0, node)` from list 0. Merged: `[1, 1, 2, 3, 4]`. Push `(5, 0, node)`. Heap: `[(4, 1, node), (5, 0, node), (6, 2, node)]`.
- Pop `(4, 1, node)` from list 1. Merged: `[1, 1, 2, 3, 4, 4]`. List 1 exhausted, nothing pushed. Heap: `[(5, 0, node), (6, 2, node)]`.
- Pop `(5, 0, node)` from list 0. Merged: `[1, 1, 2, 3, 4, 4, 5]`. List 0 exhausted. Heap: `[(6, 2, node)]`.
- Pop `(6, 2, node)` from list 2. Merged: `[1, 1, 2, 3, 4, 4, 5, 6]`. List 2 exhausted. Heap empty.
- Return `[1, 1, 2, 3, 4, 4, 5, 6]`.

### Example 2

**Input:** `lists = []`
**Output:** `[]`

**Trace:**
- The input array is empty (`k = 0`). No lists to merge.
- Return `None`, representing an empty list.

### Example 3

**Input:** `lists = [[]]`
**Output:** `[]`

**Trace:**
- There is one list, but it is empty (`head` is `None`).
- The heap is never populated because the head is `None`.
- Return `None`, representing an empty list.

---

## Solutions

### Approach 1 — Min Heap (Priority Queue)

**Intuition**

At every step, we need the globally smallest node across all `k` list heads. A min-heap of size `k` gives us that node in O(log k) time. After popping the smallest, we push its successor (if any) back into the heap. Since every node is pushed and popped exactly once, the total work is O(N log k) where N is the total number of nodes.

The key detail is avoiding direct `ListNode` comparisons inside the heap. Python's `heapq` compares tuples element-by-element, so we store `(node.val, list_index, node)`. The `list_index` is a unique tiebreaker that prevents Python from ever comparing two `ListNode` objects when values are equal.

**Algorithm**

1. Create a dummy node and set `cur` pointing to it.
2. Push `(node.val, i, node)` into the heap for each non-null list head at index `i`.
3. While the heap is not empty:
   - Pop the smallest tuple `(val, idx, node)`.
   - Attach `node` to `cur.next` and advance `cur`.
   - If `node.next` exists, push `(node.next.val, idx, node.next)` into the heap.
4. Return `dummy.next`.

**Code**

```python
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        import heapq

        dummy = ListNode()
        cur = dummy
        heap = []

        for i, head in enumerate(lists):
            if head:
                heapq.heappush(heap, (head.val, i, head))

        while heap:
            val, idx, node = heapq.heappop(heap)
            cur.next = node
            cur = cur.next
            if node.next:
                heapq.heappush(heap, (node.next.val, idx, node.next))

        return dummy.next
```

**Complexity**

- **Time: O(N log k)** — Each of the N total nodes is pushed and popped from the heap exactly once. Each heap operation costs O(log k) since the heap holds at most `k` elements.
- **Space: O(k)** — The heap contains at most one node per list at any time.

**When to use this approach**

- **Best when:** `k` is large and you want a clean, general-purpose solution. This is the standard interview answer for this problem.
- **Avoid when:** You want to minimize constant factors and `k` is very small — a simpler brute-force scan of all heads may suffice.

---

### Approach 2 — Divide and Conquer (Merge Sort Style)

**Intuition**

Instead of maintaining a heap, apply the same divide-and-conquer strategy as merge sort. Pair up the `k` lists and merge each pair using the standard two-list merge (LeetCode #21). This halves the number of lists each round. After `log k` rounds, only one merged list remains.

In each round, every node is visited once during the pairwise merges, so each round costs O(N). With `log k` rounds, the total is O(N log k) — the same asymptotic complexity as the heap approach but with lower constant overhead since there are no heap operations.

**Algorithm**

1. If `lists` is empty, return `None`.
2. While more than one list remains:
   - Create a new list `merged` for this round's results.
   - For `i = 0, 2, 4, ...`, merge `lists[i]` with `lists[i+1]` (if `i+1` exists; otherwise, carry `lists[i]` forward unchanged).
   - Replace `lists` with `merged`.
3. Return `lists[0]`.
4. The helper `merge_two` is the standard iterative two-list merge using a dummy node.

**Code**

```python
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        while len(lists) > 1:
            merged = []
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i + 1] if i + 1 < len(lists) else None
                merged.append(self.merge_two(l1, l2))
            lists = merged

        return lists[0]

    def merge_two(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        cur = dummy
        while l1 and l2:
            if l1.val <= l2.val:
                cur.next = l1
                cur = l1
                l1 = l1.next
            else:
                cur.next = l2
                cur = l2
                l2 = l2.next
        cur.next = l1 if l1 else l2
        return dummy.next
```

**Complexity**

- **Time: O(N log k)** — There are `ceil(log k)` rounds of merging. In each round, every node is compared at most once, so each round takes O(N).
- **Space: O(1)** — Aside from the `merged` list of pointers (O(k) references, not O(N) data), the merging is done in place by re-linking nodes. No heap or recursion stack is required. (If using a recursive merge helper, space would be O(N) due to the call stack.)

**When to use this approach**

- **Best when:** You want to avoid the overhead of a heap and prefer a pure linked-list solution. Also ideal when you already have a well-tested two-list merge function to reuse. Often faster in practice due to better cache behavior and no heap bookkeeping.
- **Avoid when:** The code brevity of the heap approach is preferred, or when the problem calls for a streaming/online merge (heap handles that naturally).

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Min Heap | O(N log k) | O(k) | Large k, clean general-purpose solution, streaming merges |
| Divide and Conquer | O(N log k) | O(1)* | Lower constant factors, reusing two-list merge, in-place merging |

\* O(1) when using iterative two-list merge; O(N) if recursive.

---

## Key Takeaway

Merge k Sorted Lists is the natural generalization of Merge Two Sorted Lists (#21) and tests whether you can move beyond brute force (O(Nk)) to an O(N log k) solution. Both the min-heap and divide-and-conquer approaches achieve the same time complexity through different mechanisms: the heap maintains a running window of `k` candidates, while divide-and-conquer reduces the problem by half each round. The heap is more concise and handles streaming inputs, while divide-and-conquer has lower constant overhead and reuses the two-list merge as a building block. Knowing both approaches — and the tiebreaker trick for Python's `heapq` — demonstrates a strong command of heaps, divide-and-conquer, and linked list manipulation.

---

## Related Problems

- **[21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)** — The two-list merge that serves as the building block for the divide-and-conquer approach.
- **[148. Sort List](https://leetcode.com/problems/sort-list/)** — Merge sort on a single linked list, using the same pairwise merge strategy.
- **[264. Ugly Number II](https://leetcode.com/problems/ugly-number-ii/)** — Uses a min-heap to track the next candidate across multiple sorted sequences.
- **[378. Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/)** — Heap-based merge of sorted rows to find the k-th smallest.
- **[355. Design Twitter](https://leetcode.com/problems/design-twitter/)** — Merging k sorted feeds using a heap, directly applying the pattern from this problem.
