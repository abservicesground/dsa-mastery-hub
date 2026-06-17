# ============================================================
# Problem: K Closest Points to Origin (LeetCode #973)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

import heapq

# --- Approach 1: Sort ---
# Time: O(n log n) | Space: O(n)
class SortSolution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        # Sort by Euclidean distance squared (no need for sqrt)
        points.sort(key=lambda p: p[0] ** 2 + p[1] ** 2)
        return points[:k]


# --- Approach 2: Min Heap ---
# Time: O(n + k log n) | Space: O(n)
class MinHeapSolution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        # Build heap of (distance_squared, point)
        heap = [(p[0] ** 2 + p[1] ** 2, p) for p in points]
        heapq.heapify(heap)  # O(n)
        return [heapq.heappop(heap)[1] for _ in range(k)]  # O(k log n)


# --- Approach 3: Max Heap of Size k ---
# Time: O(n log k) | Space: O(k)
class MaxHeapSolution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        # Maintain max heap of size k (negate distances for max-heap behavior)
        max_heap = []
        for x, y in points:
            dist = -(x ** 2 + y ** 2)  # Negate for max-heap
            if len(max_heap) < k:
                heapq.heappush(max_heap, (dist, [x, y]))
            elif dist > max_heap[0][0]:
                heapq.heapreplace(max_heap, (dist, [x, y]))
        return [p for _, p in max_heap]


# --- LeetCode Submission ---
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        points.sort(key=lambda p: p[0] ** 2 + p[1] ** 2)
        return points[:k]
