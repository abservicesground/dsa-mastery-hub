# Middle of the Linked List (LeetCode #876)

## Problem Statement

Given the head of a singly linked list, return the middle node. If there are two middle nodes, return the second middle node.

**Constraints:**
- Number of nodes is in range [1, 100]
- 1 ≤ Node.val ≤ 100

## Examples

**Example 1:**
```
Input: [1,2,3,4,5]
Output: node 3
Middle of 5 nodes = node at index 2.
```

**Example 2:**
```
Input: [1,2,3,4,5,6]
Output: node 4
Two middles (3 and 4), return the second one.
```

## Solutions

### Approach 1 — Slow and Fast Pointers

**Intuition**
Move slow by 1 step and fast by 2 steps. When fast reaches the end, slow is at the middle.

**Code**
```python
def middleNode(self, head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: always — optimal single-pass solution.

---

### Approach 2 — Count Then Traverse

**Intuition**
First pass: count total nodes. Second pass: traverse to node n//2.

**Code**
```python
def middleNode(self, head):
    count = 0
    node = head
    while node:
        count += 1
        node = node.next
    node = head
    for _ in range(count // 2):
        node = node.next
    return node
```

**Complexity**
- Time: O(n) — two passes. Space: O(1).

**When to use this approach**
- Best when: slow/fast trick isn't intuitive yet.
- Avoid when: single pass is preferred.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Slow/Fast | O(n) 1 pass | O(1) | Optimal |
| Count + Traverse | O(n) 2 passes | O(1) | Simpler reasoning |

## Key Takeaway

The slow/fast pointer technique ("tortoise and hare") is fundamental to linked list problems. It finds the middle in one pass and is a building block for cycle detection, finding the start of a cycle, and splitting a list in half (used in merge sort on linked lists).

## Related Problems

- [Linked List Cycle](../linked-list-cycle/) — #141 — Same slow/fast pattern
- [Reorder List](../reorder-list/) — #143 — Uses middle finding
- [Remove Nth Node From End](../remove-nth-node-from-end-of-list/) — #19
- [Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) — #234
