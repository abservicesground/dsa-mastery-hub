# ============================================================
# Problem: Last Stone Weight (LeetCode #1046)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

import heapq

# --- Approach 1: Max Heap ---
# Time: O(n log n) | Space: O(n)
class MaxHeapSolution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        # Python has min-heap, so negate values for max-heap behavior
        max_heap = [-s for s in stones]
        heapq.heapify(max_heap)

        while len(max_heap) > 1:
            first = -heapq.heappop(max_heap)   # Heaviest
            second = -heapq.heappop(max_heap)   # Second heaviest
            if first != second:
                heapq.heappush(max_heap, -(first - second))

        return -max_heap[0] if max_heap else 0


# --- Approach 2: Sort Each Iteration ---
# Time: O(n² log n) | Space: O(1)
class SortSolution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        while len(stones) > 1:
            stones.sort()
            first = stones.pop()
            second = stones.pop()
            if first != second:
                stones.append(first - second)
        return stones[0] if stones else 0


# --- LeetCode Submission ---
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        max_heap = [-s for s in stones]
        heapq.heapify(max_heap)
        while len(max_heap) > 1:
            first = -heapq.heappop(max_heap)
            second = -heapq.heappop(max_heap)
            if first != second:
                heapq.heappush(max_heap, -(first - second))
        return -max_heap[0] if max_heap else 0
