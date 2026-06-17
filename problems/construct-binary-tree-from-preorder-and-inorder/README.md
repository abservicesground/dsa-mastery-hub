# Construct Binary Tree from Preorder and Inorder Traversal

**LeetCode #105** | Medium | Array, Hash Table, Divide and Conquer, Tree, Binary Tree

## Problem Statement

Given two integer arrays `preorder` and `inorder` where `preorder` is the preorder traversal of a binary tree and `inorder` is the inorder traversal of the same tree, construct and return the binary tree.

**Constraints:**
- `1 <= preorder.length <= 3000`
- `inorder.length == preorder.length`
- `-3000 <= preorder[i], inorder[i] <= 3000`
- `preorder` and `inorder` consist of unique values.
- Each value of `inorder` also appears in `preorder`.
- `preorder` is guaranteed to be the preorder traversal of the tree.
- `inorder` is guaranteed to be the inorder traversal of the tree.

---

## Examples

### Example 1

**Input:** `preorder = [3, 9, 20, 15, 7]`, `inorder = [9, 3, 15, 20, 7]`
**Output:** `[3, 9, 20, null, null, 15, 7]`

**Trace:**
```
    preorder = [3, 9, 20, 15, 7]
    inorder  = [9, 3, 15, 20, 7]

    Step 1: preorder[0] = 3 is the root.
            Find 3 in inorder at index 1.
            Left subtree inorder:  [9]          (indices 0..0)
            Right subtree inorder: [15, 20, 7]  (indices 2..4)
            Left subtree preorder: [9]          (next 1 element)
            Right subtree preorder:[20, 15, 7]  (remaining 3 elements)

    Step 2: Left subtree -- preorder = [9], inorder = [9]
            Root = 9, no children. Leaf node.

    Step 3: Right subtree -- preorder = [20, 15, 7], inorder = [15, 20, 7]
            Root = 20.
            Left subtree inorder:  [15]  -> leaf node 15
            Right subtree inorder: [7]   -> leaf node 7

    Result:
            3
           / \
          9   20
             / \
            15   7
```

### Example 2

**Input:** `preorder = [-1]`, `inorder = [-1]`
**Output:** `[-1]`

**Trace:**
```
    Single element: root = -1, no children.

    Result:
        -1
```

### Example 3

**Input:** `preorder = [1, 2, 4, 5, 3]`, `inorder = [4, 2, 5, 1, 3]`
**Output:** `[1, 2, 3, 4, 5]`

**Trace:**
```
    preorder = [1, 2, 4, 5, 3]
    inorder  = [4, 2, 5, 1, 3]

    Root = 1 (preorder[0]).
    In inorder, 1 is at index 3.
    Left subtree:  inorder [4, 2, 5], preorder [2, 4, 5]
    Right subtree: inorder [3],       preorder [3]

    Left subtree root = 2. In inorder [4, 2, 5], index 1.
      Left:  inorder [4], preorder [4] -> leaf 4
      Right: inorder [5], preorder [5] -> leaf 5

    Right subtree root = 3. Leaf node.

    Result:
          1
         / \
        2   3
       / \
      4   5
```

---

## Solutions

### Approach 1 -- Recursive with Index Slicing

**Intuition**

In a preorder traversal the first element is always the root of the (sub)tree. Once you know the root, find its position in the inorder array -- everything to the left of that position belongs to the left subtree and everything to the right belongs to the right subtree. You can then split both arrays accordingly and recurse. This directly mirrors how preorder (root, left, right) and inorder (left, root, right) encode tree structure.

**Algorithm**

1. Base case: if either `preorder` or `inorder` is empty, return `None`.
2. The root is `preorder[0]`. Create a `TreeNode` with that value.
3. Find the index `mid` of the root value in `inorder`.
4. `mid` tells you the left subtree has `mid` nodes:
   - Left subtree: `preorder[1:mid+1]` and `inorder[:mid]`.
   - Right subtree: `preorder[mid+1:]` and `inorder[mid+1:]`.
5. Recursively build the left and right subtrees.
6. Return the root node.

**Code**

```python
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder or not inorder:
            return None

        root = TreeNode(preorder[0])
        mid = inorder.index(preorder[0])  # O(n) linear scan each call

        root.left = self.buildTree(preorder[1:mid + 1], inorder[:mid])
        root.right = self.buildTree(preorder[mid + 1:], inorder[mid + 1:])

        return root
```

**Complexity**

- **Time: O(n^2)** -- Each recursive call does an `inorder.index()` scan that is O(n) in the worst case (e.g., a skewed tree), and array slicing creates new lists each time. For a balanced tree this averages closer to O(n log n), but worst case is quadratic.
- **Space: O(n^2)** -- Array slicing creates new copies at each level. The recursion stack itself is O(h) where h is the tree height.

**When to use this approach**

- **Best when:** You want the clearest, most readable solution for an interview whiteboard. The logic maps directly to the recursive definition and is easy to explain.
- **Avoid when:** Performance matters on large inputs. The repeated `index()` calls and array copies make this significantly slower than the hash map approach.

---

### Approach 2 -- Recursive with Hash Map (Optimized Lookup)

**Intuition**

The bottleneck in Approach 1 is the `inorder.index()` call -- a linear scan repeated at every recursive call. By pre-building a hash map from each value in `inorder` to its index, every lookup becomes O(1). Instead of slicing arrays, pass index boundaries to track the current subtree's range. This brings the total time down to O(n).

**Algorithm**

1. Build a dictionary `inorder_map` mapping each value in `inorder` to its index.
2. Initialize a pointer `preorder_idx` starting at 0 -- this tracks which element in `preorder` is the next root to process.
3. Define a helper `build(left, right)` that constructs the subtree for `inorder[left..right]`:
   - If `left > right`, the range is empty -- return `None`.
   - The root value is `preorder[preorder_idx]`. Increment `preorder_idx`.
   - Look up the root's position `mid` in `inorder_map`.
   - Recursively build `root.left = build(left, mid - 1)` (must be first -- preorder visits left before right).
   - Recursively build `root.right = build(mid + 1, right)`.
   - Return the root.
4. Call `build(0, len(inorder) - 1)`.

**Code**

```python
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_map = {val: idx for idx, val in enumerate(inorder)}
        self.preorder_idx = 0

        def build(left: int, right: int) -> Optional[TreeNode]:
            if left > right:
                return None

            root_val = preorder[self.preorder_idx]
            self.preorder_idx += 1
            root = TreeNode(root_val)

            mid = inorder_map[root_val]  # O(1) lookup instead of O(n) scan

            root.left = build(left, mid - 1)    # build left subtree first
            root.right = build(mid + 1, right)  # then right subtree

            return root

        return build(0, len(inorder) - 1)
```

**Complexity**

- **Time: O(n)** -- Each node is created exactly once. The hash map lookup is O(1), and the preorder pointer advances n times total across all recursive calls.
- **Space: O(n)** -- The hash map stores n entries. The recursion stack uses O(h) space where h is the tree height (O(n) worst case for a skewed tree, O(log n) for balanced).

**When to use this approach**

- **Best when:** You want optimal performance and are comfortable explaining the index-boundary recursion. This is the preferred interview solution when the interviewer cares about efficiency.
- **Avoid when:** The constraint is tiny and you want maximum clarity. The slicing approach is more immediately readable, and for n <= 3000 both run fast enough.

---

## Approach Comparison

| Approach | Time | Space | Root Lookup | Best For |
|---|---|---|---|---|
| Recursive with Slicing | O(n^2) | O(n^2) | O(n) `index()` each call | Clarity, whiteboard interviews |
| Recursive with Hash Map | O(n) | O(n) | O(1) dictionary lookup | Optimal performance, follow-up optimization |

---

## Key Takeaway

The fundamental insight is that **preorder traversal identifies roots and inorder traversal separates left from right**. The first element of any preorder sequence is the root; finding that root in the inorder sequence splits the remaining nodes into left-subtree and right-subtree groups. This root-identification-plus-splitting pattern is the basis for reconstructing any binary tree from two traversals. The leap from O(n^2) to O(n) comes entirely from replacing a linear search with a hash map -- a pattern that appears frequently in tree and array problems where repeated lookups are the bottleneck.

---

## Related Problems

- **[106. Construct Binary Tree from Inorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/)** -- Same splitting logic but the root is the last element in postorder instead of the first.
- **[889. Construct Binary Tree from Preorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-postorder-traversal/)** -- Harder variant where the tree is not uniquely determined without inorder.
- **[297. Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/)** -- General tree reconstruction using a custom encoding.
- **[102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/)** -- Foundational tree traversal that complements understanding of preorder and inorder.
- **[144. Binary Tree Preorder Traversal](https://leetcode.com/problems/binary-tree-preorder-traversal/)** -- Understand the traversal order this problem depends on.
