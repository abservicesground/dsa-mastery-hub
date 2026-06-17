# ============================================================
# Problem: Reverse Nodes in k-Group (LeetCode #25)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# --- Approach 1: Iterative ---
# Time: O(n) | Space: O(1)
class IterativeSolution:
    def reverseKGroup(self, head: ListNode, k: int) -> ListNode:
        dummy = ListNode(0, head)
        prev_group = dummy

        while True:
            # Check if k nodes remain
            kth = prev_group
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next

            next_group = kth.next
            # Reverse k nodes
            prev, curr = kth.next, prev_group.next
            for _ in range(k):
                curr.next, prev, curr = prev, curr, curr.next

            # Reconnect
            tmp = prev_group.next   # Will become end of reversed group
            prev_group.next = prev  # Connect to new head of reversed group
            prev_group = tmp        # Move to end for next iteration

        return dummy.next


# --- LeetCode Submission ---
class Solution:
    def reverseKGroup(self, head: ListNode, k: int) -> ListNode:
        dummy = ListNode(0, head)
        prev_group = dummy
        while True:
            kth = prev_group
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next
            next_group = kth.next
            prev, curr = kth.next, prev_group.next
            for _ in range(k):
                curr.next, prev, curr = prev, curr, curr.next
            tmp = prev_group.next
            prev_group.next = prev
            prev_group = tmp
        return dummy.next
