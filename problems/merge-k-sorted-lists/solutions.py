"""
Merge k Sorted Lists — LeetCode #23 (Hard)

Original baseline solution credit: Gregory Hogg (@gahogg)
https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: min heap (priority queue) and
divide and conquer (merge sort style pairwise merging).
"""

import heapq
from typing import List, Optional


# Definition for singly-linked list (provided by LeetCode).
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# ==============================================================================
# Approach 1: Min Heap (Priority Queue)
# ==============================================================================
# Time:  O(N log k) — each of the N nodes is pushed/popped once; heap ops cost O(log k)
# Space: O(k)       — the heap holds at most one node per list

class MinHeapSolution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode()  # dummy head to simplify edge cases
        cur = dummy
        heap = []

        # Seed the heap with the head of each non-empty list.
        # Tuple format: (node value, list index, node reference).
        # The list index acts as a tiebreaker so Python never compares ListNode objects.
        for i, head in enumerate(lists):
            if head:
                heapq.heappush(heap, (head.val, i, head))

        while heap:
            val, idx, node = heapq.heappop(heap)  # pop the globally smallest node
            cur.next = node   # attach it to the merged list
            cur = cur.next    # advance the merge pointer

            # If this list has more nodes, push the next one into the heap
            if node.next:
                heapq.heappush(heap, (node.next.val, idx, node.next))

        return dummy.next  # skip the dummy to return the real head


# ==============================================================================
# Approach 2: Divide and Conquer (Merge Sort Style)
# ==============================================================================
# Time:  O(N log k) — log k rounds of merging; each round visits all N nodes once
# Space: O(1)       — iterative two-list merge uses constant extra space

class DivideAndConquerSolution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        # Repeatedly pair up lists and merge each pair until one list remains
        while len(lists) > 1:
            merged = []
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i + 1] if i + 1 < len(lists) else None  # odd list carries forward
                merged.append(self._merge_two(l1, l2))
            lists = merged  # halve the number of lists each round

        return lists[0]

    def _merge_two(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        """Merge two sorted linked lists using the iterative dummy-node technique."""
        dummy = ListNode()
        cur = dummy

        while l1 and l2:
            if l1.val <= l2.val:
                cur.next = l1        # attach the smaller node
                cur = l1
                l1 = l1.next         # advance list 1
            else:
                cur.next = l2        # attach the smaller node
                cur = l2
                l2 = l2.next         # advance list 2

        # Append whichever list still has remaining nodes
        cur.next = l1 if l1 else l2

        return dummy.next


# ==============================================================================
# LeetCode submission (uses the min heap approach)
# ==============================================================================

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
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
