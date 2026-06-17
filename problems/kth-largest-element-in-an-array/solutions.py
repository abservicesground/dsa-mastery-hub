"""
Kth Largest Element in an Array — LeetCode #215 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains three approaches: sort, max heap, and min heap of size k.
"""

import heapq
from typing import List


# ==============================================================================
# Approach 1: Sort
# ==============================================================================
# Time:  O(n log n) — dominated by the sort
# Space: O(1)       — in-place sort (no extra data structures)

class SortSolution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums.sort()                  # sort ascending
        return nums[len(nums) - k]   # kth largest is at index n - k


# ==============================================================================
# Approach 2: Max Heap
# ==============================================================================
# Time:  O(n + k log n) — O(n) to heapify, O(log n) per pop for k pops
# Space: O(n)           — negated copy of the array for max heap simulation

class MaxHeapSolution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Python's heapq is a min heap — negate values to simulate a max heap
        nums = [-x for x in nums]
        heapq.heapify(nums)          # build heap in O(n)

        # Pop the k-1 largest elements (we discard these)
        for _ in range(k - 1):
            heapq.heappop(nums)

        # The next pop gives the kth largest (negate to restore original value)
        return -heapq.heappop(nums)


# ==============================================================================
# Approach 3: Min Heap of Size k (Optimal for small k)
# ==============================================================================
# Time:  O(n log k) — each element may trigger an O(log k) heap operation
# Space: O(k)       — the heap holds exactly k elements at all times

class MinHeapSizeKSolution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Seed the heap with the first k elements
        min_heap = nums[:k]
        heapq.heapify(min_heap)      # O(k) to build the initial heap

        # Process the remaining elements one by one
        for num in nums[k:]:
            if num > min_heap[0]:     # only push if larger than current kth largest
                heapq.heapreplace(min_heap, num)  # pop-then-push in one O(log k) step

        # The root of the min heap is the smallest of the k largest = kth largest
        return min_heap[0]


# ==============================================================================
# LeetCode submission (uses the min heap of size k approach)
# ==============================================================================

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        min_heap = nums[:k]
        heapq.heapify(min_heap)
        for num in nums[k:]:
            if num > min_heap[0]:
                heapq.heapreplace(min_heap, num)
        return min_heap[0]
