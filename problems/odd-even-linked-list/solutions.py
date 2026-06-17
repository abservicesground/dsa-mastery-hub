# ============================================================
# Problem: Odd Even Linked List (LeetCode #328)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val; self.next = next

class Solution:
    def oddEvenList(self, head: ListNode) -> ListNode:
        if not head: return head
        odd, even = head, head.next
        even_head = even
        while even and even.next:
            odd.next = even.next; odd = odd.next
            even.next = odd.next; even = even.next
        odd.next = even_head
        return head
