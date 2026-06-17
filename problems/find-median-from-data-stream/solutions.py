# ============================================================
# Problem: Find Median from Data Stream (LeetCode #295)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

import heapq
from sortedcontainers import SortedList


# --- Approach 1: Two Heaps ---
# Time: addNum O(log n), findMedian O(1) | Space: O(n)
class TwoHeapsSolution:
    def __init__(self):
        self.max_heap = []  # Left half (negated for max-heap behavior)
        self.min_heap = []  # Right half

    def addNum(self, num: int) -> None:
        # Always add to max_heap first (left half)
        heapq.heappush(self.max_heap, -num)

        # Ensure max_heap's largest ≤ min_heap's smallest
        if self.max_heap and self.min_heap and (-self.max_heap[0]) > self.min_heap[0]:
            val = -heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, val)

        # Balance sizes: max_heap can have at most 1 more than min_heap
        if len(self.max_heap) > len(self.min_heap) + 1:
            val = -heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, val)
        elif len(self.min_heap) > len(self.max_heap):
            val = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -val)

    def findMedian(self) -> float:
        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        return (-self.max_heap[0] + self.min_heap[0]) / 2.0


# --- Approach 2: Sorted List (Balanced BST) ---
# Time: addNum O(log n), findMedian O(1) | Space: O(n)
# Uses sortedcontainers.SortedList (available on LeetCode)
class SortedListSolution:
    def __init__(self):
        self.sorted_nums = SortedList()

    def addNum(self, num: int) -> None:
        self.sorted_nums.add(num)  # O(log n) insertion

    def findMedian(self) -> float:
        n = len(self.sorted_nums)
        mid = n // 2
        if n % 2 == 1:
            return self.sorted_nums[mid]
        return (self.sorted_nums[mid - 1] + self.sorted_nums[mid]) / 2.0


# --- LeetCode Submission ---
class MedianFinder:
    def __init__(self):
        self.max_heap = []
        self.min_heap = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.max_heap, -num)
        if self.max_heap and self.min_heap and (-self.max_heap[0]) > self.min_heap[0]:
            heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))
        if len(self.max_heap) > len(self.min_heap) + 1:
            heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))
        elif len(self.min_heap) > len(self.max_heap):
            heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))

    def findMedian(self) -> float:
        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        return (-self.max_heap[0] + self.min_heap[0]) / 2.0
