# Linked List Cycle

**LeetCode #141** | Easy | Linked List, Two Pointers, Hash Table

## Problem Statement

Given the `head` of a linked list, determine whether the list contains a **cycle**. A cycle exists if some node in the list can be reached again by continuously following the `next` pointer. Internally, `pos` denotes the index of the node that the tail's `next` pointer connects to. If `pos` is `-1`, there is no cycle. Note that `pos` is **not** passed as a parameter — it is used only to describe the list's structure.

Return `True` if the linked list has a cycle, otherwise return `False`.

**Constraints:**
- `0 <= number of nodes <= 10^4`
- `-10^5 <= Node.val <= 10^5`
- `pos` is `-1` or a **valid index** in the linked list.

---

## Examples

### Example 1

**Input:** `head = [3, 2, 0, -4]`, `pos = 1`
**Output:** `True`

**Trace:**
- The list has nodes: 3 -> 2 -> 0 -> -4.
- The tail node (-4) connects back to node at index 1 (value 2).
- Following pointers: 3 -> 2 -> 0 -> -4 -> 2 -> 0 -> -4 -> ... (infinite loop).
- A cycle exists, so return `True`.

### Example 2

**Input:** `head = [1, 2]`, `pos = 0`
**Output:** `True`

**Trace:**
- The list has nodes: 1 -> 2.
- The tail node (2) connects back to node at index 0 (value 1).
- Following pointers: 1 -> 2 -> 1 -> 2 -> ... (infinite loop).
- A cycle exists, so return `True`.

### Example 3

**Input:** `head = [1]`, `pos = -1`
**Output:** `False`

**Trace:**
- The list has a single node: 1 -> None.
- `pos = -1` means the tail does not connect to any node.
- The traversal terminates at `None`. No cycle exists, so return `False`.

---

## Solutions

### Approach 1 — Hash Set (Visited Nodes)

**Intuition**

The most direct way to detect a cycle is to remember every node we visit. As we traverse the list, we store each node in a set. If we ever visit a node that is already in the set, we have found a cycle. If we reach `None` (the end of the list), no cycle exists. This leverages the fact that in a cycle, at least one node must be revisited.

**Algorithm**

1. Create an empty set `visited` to track nodes we have seen.
2. Start at `head` and traverse the list node by node.
3. At each node:
   - If the node is already in `visited`, return `True` (cycle detected).
   - Otherwise, add the node to `visited`.
4. If the traversal reaches `None`, return `False` (no cycle).

**Code**

```python
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        visited = set()  # stores node references we have already seen

        current = head
        while current is not None:
            if current in visited:
                return True   # this node was seen before — cycle detected
            visited.add(current)  # mark this node as visited
            current = current.next

        return False  # reached the end of the list — no cycle
```

**Complexity**

- **Time: O(n)** — Each node is visited at most once before either finding a cycle or reaching the end.
- **Space: O(n)** — In the worst case (no cycle), every node is stored in the set.

**When to use this approach**

- **Best when:** You need a straightforward, easy-to-understand solution, or when the problem also requires identifying *which* node the cycle starts at (the set already has that information).
- **Avoid when:** Memory is constrained. Storing every node reference costs O(n) extra space, which is unnecessary for a simple yes/no cycle check.

---

### Approach 2 — Floyd's Tortoise and Hare (Two Pointers)

**Intuition**

Imagine two runners on a circular track: a slow runner (tortoise) moving one step at a time and a fast runner (hare) moving two steps at a time. If the track is circular, the fast runner will eventually lap the slow runner and they will meet. If the track is straight (no cycle), the fast runner reaches the end first. This is Floyd's cycle detection algorithm — use two pointers at different speeds, and if they ever point to the same node, a cycle exists.

**Algorithm**

1. Initialize two pointers, `slow` and `fast`, both starting at `head`.
2. Move `slow` one step forward and `fast` two steps forward on each iteration.
3. If `fast` reaches `None` or `fast.next` is `None`, the list has no cycle — return `False`.
4. If `slow` and `fast` point to the same node, a cycle exists — return `True`.

**Code**

```python
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head  # both pointers start at the head

        while fast and fast.next:
            fast = fast.next.next  # hare moves two steps
            slow = slow.next      # tortoise moves one step
            if slow is fast:
                return True  # pointers met — cycle detected

        return False  # fast reached the end — no cycle
```

**Complexity**

- **Time: O(n)** — In the worst case, the slow pointer traverses the entire list once. If a cycle exists, the fast pointer closes the gap by one node per iteration, so they meet within at most n steps.
- **Space: O(1)** — Only two pointer variables are used regardless of list size.

**When to use this approach**

- **Best when:** You need constant-space cycle detection. This is the standard optimal approach for linked list cycle problems and is expected in interviews.
- **Avoid when:** You also need to collect all visited nodes for further processing (the hash set approach is more convenient for that).

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Hash Set (Visited Nodes) | O(n) | O(n) | Simplicity, also identifying the cycle start node |
| Floyd's Tortoise and Hare | O(n) | O(1) | Optimal space, interview default |

---

## Key Takeaway

Linked List Cycle is the classic introduction to **Floyd's cycle detection algorithm**. The core insight is that two pointers moving at different speeds will always meet inside a cycle — the fast pointer closes the gap by exactly one node per step. This O(1)-space technique generalizes beyond linked lists: it applies to any sequence of values that eventually repeats (functional graphs, iterated functions, pseudorandom number generators). Whenever you suspect a repeated-state problem, think "tortoise and hare."

---

## Related Problems

- **[142. Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/)** — Extends this problem to find the exact node where the cycle begins, using a second phase of Floyd's algorithm.
- **[202. Happy Number](https://leetcode.com/problems/happy-number/)** — Uses Floyd's cycle detection on the sequence of digit-square sums to detect infinite loops.
- **[287. Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/)** — Models array indices as a linked list and applies Floyd's algorithm to find the duplicate.
- **[160. Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists/)** — Another two-pointer technique on linked lists, finding where two lists merge.
- **[876. Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/)** — Uses the slow/fast pointer pattern to find the middle node in one pass.
