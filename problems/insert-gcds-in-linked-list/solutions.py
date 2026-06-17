# ============================================================
# Problem: Insert Greatest Common Divisors in Linked List (LeetCode #2807)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from math import gcd

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# --- Approach 1: Linear Traversal ---
# Time: O(n * log(max_val)) | Space: O(1)
class LinearSolution:
    def insertGreatestCommonDivisors(self, head: ListNode) -> ListNode:
        current = head
        while current and current.next:
            gcd_val = gcd(current.val, current.next.val)
            new_node = ListNode(gcd_val, current.next)
            current.next = new_node
            current = new_node.next  # Skip past inserted node
        return head


# --- LeetCode Submission ---
class Solution:
    def insertGreatestCommonDivisors(self, head: ListNode) -> ListNode:
        current = head
        while current and current.next:
            gcd_val = gcd(current.val, current.next.val)
            new_node = ListNode(gcd_val, current.next)
            current.next = new_node
            current = new_node.next
        return head
