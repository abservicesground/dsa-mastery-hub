# Copy List with Random Pointer

**LeetCode #138** | Medium | Linked List, Hash Table

## Problem Statement

Given a linked list of length `n` where each node contains an additional `random` pointer that can point to any node in the list or `null`, construct a **deep copy** of the list.

Each node has two pointers:
- `next` — points to the next node in the list (or `null` for the tail).
- `random` — points to any node in the list or `null`.

Return the head of the copied list. The deep copy must consist of entirely new nodes — no pointers in the new list should reference nodes in the original list.

**Constraints:**
- `0 <= n <= 1000`
- `-10^4 <= Node.val <= 10^4`
- `Node.random` is `null` or points to a node in the list.

---

## Examples

### Example 1

**Input:** `head = [[7, null], [13, 0], [11, 4], [10, 2], [1, 0]]`

Each pair is `[val, random_index]` where `random_index` is the index of the node that `random` points to (or `null`).

**Output:** `[[7, null], [13, 0], [11, 4], [10, 2], [1, 0]]`

**Trace (Hash Map approach):**
- **Pass 1 — Create clones:**
  - Node(7) -> clone Node(7)
  - Node(13) -> clone Node(13)
  - Node(11) -> clone Node(11)
  - Node(10) -> clone Node(10)
  - Node(1) -> clone Node(1)
  - Store all mappings in `old_to_new` hash map.
- **Pass 2 — Wire pointers:**
  - clone(7).next = clone(13), clone(7).random = null
  - clone(13).next = clone(11), clone(13).random = clone(7)  (index 0)
  - clone(11).next = clone(10), clone(11).random = clone(1)  (index 4)
  - clone(10).next = clone(1), clone(10).random = clone(11)  (index 2)
  - clone(1).next = null, clone(1).random = clone(7)         (index 0)
- Return clone(7) as the new head.

### Example 2

**Input:** `head = [[1, 1], [2, 1]]`
**Output:** `[[1, 1], [2, 1]]`

**Trace:**
- **Pass 1:** clone Node(1), clone Node(2). Map both.
- **Pass 2:**
  - clone(1).next = clone(2), clone(1).random = clone(2) (index 1)
  - clone(2).next = null, clone(2).random = clone(2)     (index 1, points to itself)
- Return clone(1).

### Example 3

**Input:** `head = [[3, null], [3, 0], [3, null]]`
**Output:** `[[3, null], [3, 0], [3, null]]`

**Trace:**
- Three nodes all with value 3. Despite identical values, each is a distinct node.
- **Pass 1:** Create three separate clone nodes.
- **Pass 2:** Wire next and random pointers using the hash map (identity-based, not value-based).
- This example highlights why we map by node identity, not by value.

---

## Solutions

### Approach 1 — Hash Map (Two-Pass)

**Intuition**

The fundamental challenge is that when you clone a node, its `random` pointer might reference a node that hasn't been cloned yet. A hash map solves this cleanly: first pass creates all the clone nodes and maps each original node to its clone. Second pass wires up `next` and `random` pointers by looking up the clones in the map.

This is the baseline approach.

**Algorithm**

1. Handle the edge case: if `head` is `null`, return `null`.
2. **Pass 1:** Walk the original list. For each node, create a new node with the same value and store the mapping `original -> clone` in a hash map.
3. **Pass 2:** Walk the original list again. For each node:
   - Set `clone.next = map[original.next]` (or `null` if `original.next` is `null`).
   - Set `clone.random = map[original.random]` (or `null` if `original.random` is `null`).
4. Return `map[head]` — the clone of the original head.

**Code**

```python
class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        old_to_new = {}

        # Pass 1: create a clone node for every original node
        current = head
        while current:
            old_to_new[current] = Node(current.val)
            current = current.next

        # Pass 2: wire up next and random pointers using the map
        current = head
        while current:
            clone = old_to_new[current]
            clone.next = old_to_new.get(current.next)
            clone.random = old_to_new.get(current.random)
            current = current.next

        return old_to_new[head]
```

**Complexity**

- **Time: O(n)** — Two linear passes through the list, each doing O(1) work per node.
- **Space: O(n)** — The hash map stores n key-value pairs mapping originals to clones.

**When to use this approach**

- **Best when:** Clarity and correctness matter most. The two-pass pattern is easy to understand, debug, and extend to more complex graph-cloning problems.
- **Avoid when:** You need O(1) extra space (rare in practice, but may be asked in interviews).

---

### Approach 2 — Interleaving Nodes (Optimal Space)

**Intuition**

Instead of using a hash map to find the clone of any node, we embed the clones directly into the original list. After each original node, we insert its clone: `A -> A' -> B -> B' -> C -> C'`. Now the clone of any node is simply `node.next`, which gives us O(1) lookup without a hash map. We then wire random pointers, and finally separate the two interleaved lists.

**Algorithm**

1. **Step 1 — Interleave clones:** For each original node, create a clone and insert it right after the original.
2. **Step 2 — Wire random pointers:** For each original node, set `clone.random = original.random.next` (the clone of the random target). If `original.random` is `null`, set `clone.random = null`.
3. **Step 3 — Separate lists:** Walk through the interleaved list, extracting the clone nodes into their own list and restoring the original list.

**Code**

```python
class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        # Step 1: insert a clone after each original node
        # A -> B -> C  becomes  A -> A' -> B -> B' -> C -> C'
        current = head
        while current:
            clone = Node(current.val)
            clone.next = current.next   # clone points to original's next
            current.next = clone        # original now points to clone
            current = clone.next        # advance to the next original node

        # Step 2: wire random pointers for the clones
        current = head
        while current:
            clone = current.next
            if current.random:
                clone.random = current.random.next  # random's clone is right after it
            else:
                clone.random = None
            current = clone.next  # skip to next original node

        # Step 3: separate the interleaved list into original and clone lists
        clone_head = head.next
        current = head
        while current:
            clone = current.next
            current.next = clone.next             # restore original list
            if clone.next:
                clone.next = clone.next.next      # wire clone's next to next clone
            current = current.next                # advance in original list

        return clone_head
```

**Complexity**

- **Time: O(n)** — Three linear passes through the list.
- **Space: O(1)** — No hash map or auxiliary data structure; clones are woven into the existing list structure (the output nodes themselves do not count as extra space).

**When to use this approach**

- **Best when:** You need O(1) auxiliary space, or the interviewer specifically asks for an in-place solution.
- **Avoid when:** Code clarity is paramount. The interleaving logic is trickier to implement correctly — off-by-one errors in pointer manipulation are common. The hash map approach is safer under time pressure.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Hash Map (Two-Pass) | O(n) | O(n) | Clarity, correctness, general graph cloning |
| Interleaving Nodes | O(n) | O(1) | Space optimization, in-place requirement |

---

## Key Takeaway

The core pattern in this problem is the **old-to-new mapping**: when cloning a structure with cross-references (random pointers, graph edges, etc.), you need a way to translate "original node X" into "clone of X." The hash map approach makes this explicit — `old_to_new[original]` gives you the clone instantly. This same pattern appears in Clone Graph (#133), where you map original graph nodes to their clones, and in any problem where you must deep copy a structure with arbitrary internal references. The interleaving approach is a clever O(1)-space encoding of the same mapping, but the conceptual foundation is identical: establish a correspondence between old and new nodes before wiring pointers.

---

## Related Problems

- **[133. Clone Graph](https://leetcode.com/problems/clone-graph/)** — Same old-to-new mapping pattern applied to an undirected graph with BFS/DFS.
- **[141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)** — Foundational linked list traversal with the fast/slow pointer technique.
- **[143. Reorder List](https://leetcode.com/problems/reorder-list/)** — Pointer manipulation on linked lists requiring careful rewiring.
- **[1485. Clone Binary Tree With Random Pointer](https://leetcode.com/problems/clone-binary-tree-with-random-pointer/)** — Extends the clone-with-random pattern to binary trees.
- **[382. Linked List Random Node](https://leetcode.com/problems/linked-list-random-node/)** — Another linked list problem involving randomness, solved with reservoir sampling.
