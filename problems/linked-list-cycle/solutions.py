"""
Linked List Cycle — LeetCode #141 (Easy)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches, progressing from straightforward to optimal.
"""

from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


# ==============================================================================
# Approach 1: Hash Set (Visited Nodes)
# ==============================================================================
# Time:  O(n) — each node is visited at most once
# Space: O(n) — set stores up to n node references in the worst case

class HashSetSolution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        visited = set()  # stores node references we have already seen

        current = head
        while current is not None:
            if current in visited:
                return True   # this node was seen before — cycle detected
            visited.add(current)  # mark this node as visited
            current = current.next

        return False  # reached the end of the list — no cycle


# ==============================================================================
# Approach 2: Floyd's Tortoise and Hare — Two Pointers (Optimal)
# ==============================================================================
# Time:  O(n) — fast pointer closes the gap by one node per step inside a cycle
# Space: O(1) — only two pointer variables regardless of list size

class FloydTwoPointerSolution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head  # both pointers start at the head

        while fast and fast.next:
            fast = fast.next.next  # hare moves two steps forward
            slow = slow.next      # tortoise moves one step forward
            if slow is fast:
                return True  # pointers met — cycle detected

        return False  # fast reached the end — no cycle


# ==============================================================================
# LeetCode submission (uses the optimal Floyd's two-pointer approach)
# ==============================================================================

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            if slow is fast:
                return True
        return False
