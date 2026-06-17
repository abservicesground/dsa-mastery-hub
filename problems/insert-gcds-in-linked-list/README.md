# Insert Greatest Common Divisors in Linked List (LeetCode #2807)

## Problem Statement

Given the head of a linked list, insert a new node with the GCD of every two adjacent nodes between them. Return the modified list.

**Constraints:**
- Number of nodes in [1, 5000]
- 1 ≤ Node.val ≤ 1000

## Examples

**Example 1:**
```
Input: head = [18,6,10,3]
Output: [18,6,6,2,10,1,3]
GCD(18,6) = 6, GCD(6,10) = 2, GCD(10,3) = 1
```

## Solutions

### Approach 1 — Linear Traversal

**Intuition**
Traverse the list. For each pair of adjacent nodes, compute their GCD and insert a new node between them.

**Code**
```python
def insertGreatestCommonDivisors(self, head):
    from math import gcd
    current = head
    while current and current.next:
        gcd_val = gcd(current.val, current.next.val)
        new_node = ListNode(gcd_val, current.next)
        current.next = new_node
        current = new_node.next  # Skip the inserted node
    return head
```

**Complexity**
- Time: O(n × log(max_val)) — GCD computation per pair. Space: O(1) extra (new nodes don't count as auxiliary).

**When to use this approach**
- Best when: always — straightforward linked list manipulation.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Linear Traversal | O(n log V) | O(1) | Only approach needed |

## Key Takeaway

This is a linked list insertion problem combined with basic math (GCD via Euclidean algorithm). The key is advancing the pointer past the newly inserted node to avoid infinite loops.

## Related Problems

- [Reverse Linked List](../reverse-linked-list/) — #206
- [Merge Two Sorted Lists](../merge-two-sorted-lists/) — #21
- [Remove Duplicates from Sorted List](../remove-duplicates-from-sorted-list/) — #83
