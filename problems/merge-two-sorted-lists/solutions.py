"""
Merge Two Sorted Lists — LeetCode #21 (Easy)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: iterative with a dummy node and recursive.
"""

from typing import Optional


# Definition for singly-linked list (provided by LeetCode).
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# ==============================================================================
# Approach 1: Iterative with Dummy Node
# ==============================================================================
# Time:  O(n + m) — each node is visited exactly once
# Space: O(1)     — only a fixed number of pointers; nodes are re-linked in place

class IterativeDummyNodeSolution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()  # dummy head avoids special-casing the first node
        cur = dummy

        while list1 and list2:
            if list1.val < list2.val:
                cur.next = list1       # attach the smaller node
                cur = list1            # advance the merge pointer
                list1 = list1.next     # move list1 forward
            else:
                cur.next = list2       # list2 value is smaller or equal
                cur = list2            # advance the merge pointer
                list2 = list2.next     # move list2 forward

        # One list may still have remaining nodes — append them directly
        # (they are already sorted, so no further comparisons needed)
        cur.next = list1 if list1 else list2

        return dummy.next  # skip the dummy to return the real head


# ==============================================================================
# Approach 2: Recursive
# ==============================================================================
# Time:  O(n + m) — one recursive call per node across both lists
# Space: O(n + m) — recursion stack depth equals total number of nodes

class RecursiveSolution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Base cases: if one list is empty, the answer is the other list
        if not list1:
            return list2
        if not list2:
            return list1

        # Pick the smaller head and recurse on the rest
        if list1.val <= list2.val:
            list1.next = self.mergeTwoLists(list1.next, list2)  # merge remainder after list1's head
            return list1
        else:
            list2.next = self.mergeTwoLists(list1, list2.next)  # merge remainder after list2's head
            return list2


# ==============================================================================
# LeetCode submission (uses the iterative dummy node approach)
# ==============================================================================

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        cur = dummy
        while list1 and list2:
            if list1.val < list2.val:
                cur.next = list1
                cur = list1
                list1 = list1.next
            else:
                cur.next = list2
                cur = list2
                list2 = list2.next
        cur.next = list1 if list1 else list2
        return dummy.next
