# Serialize and Deserialize Binary Tree (LeetCode #297)

## Problem Statement

Design an algorithm to serialize a binary tree into a string and deserialize that string back into the original tree structure. There is no restriction on how the serialization/deserialization algorithm should work — you just need to ensure a binary tree can be serialized to a string and that this string can be deserialized back to the original tree.

**Constraints:**
- 0 ≤ number of nodes ≤ 10⁴
- -1000 ≤ Node.val ≤ 1000

## Examples

**Example 1:**
```
Input: root = [1,2,3,null,null,4,5]
        1
       / \
      2   3
         / \
        4   5

Serialized (preorder): "1,2,N,N,3,4,N,N,5,N,N"
Deserialized back to the same tree.
```

**Example 2:**
```
Input: root = []
Serialized: "N"
```

## Solutions

### Approach 1 — Preorder DFS

**Intuition**
Preorder traversal (root → left → right) with null markers uniquely determines a binary tree. Serialize by visiting each node and recording its value (or 'N' for null). Deserialize by consuming tokens in the same preorder order — the first token is the root, then recursively build left and right subtrees.

**Algorithm**
Serialize:
1. DFS preorder. Append node value or 'N' for null.
2. Join with commas.

Deserialize:
1. Split by comma into token iterator.
2. Consume next token: if 'N', return None.
3. Otherwise create node, recursively build left then right.

**Code**
```python
class Codec:
    def serialize(self, root):
        tokens = []
        def dfs(node):
            if not node:
                tokens.append('N')
                return
            tokens.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return ','.join(tokens)

    def deserialize(self, data):
        tokens = iter(data.split(','))
        def build():
            val = next(tokens)
            if val == 'N':
                return None
            node = TreeNode(int(val))
            node.left = build()
            node.right = build()
            return node
        return build()
```

**Complexity**
- Time: O(n) — visit each node once in both serialize and deserialize.
- Space: O(n) — the string and recursion stack (O(h) stack, O(n) string).

**When to use this approach**
- Best when: you want the simplest, most elegant solution. The deserialize function mirrors serialize perfectly.
- Avoid when: you need an iterative solution (BFS is more natural iteratively).

---

### Approach 2 — BFS (Level-Order)

**Intuition**
Serialize level by level using a queue, recording 'N' for null children. Deserialize by processing tokens level by level, attaching children to each parent node in order.

**Algorithm**
Serialize:
1. BFS with a queue. For each node, append value or 'N'.
2. Enqueue children of non-null nodes.

Deserialize:
1. Create root from first token.
2. BFS: for each node in queue, read two tokens (left child, right child).

**Code**
```python
class Codec:
    def serialize(self, root):
        if not root:
            return 'N'
        tokens = []
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node:
                tokens.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else:
                tokens.append('N')
        return ','.join(tokens)

    def deserialize(self, data):
        tokens = data.split(',')
        if tokens[0] == 'N':
            return None
        root = TreeNode(int(tokens[0]))
        queue = deque([root])
        i = 1
        while queue:
            node = queue.popleft()
            if tokens[i] != 'N':
                node.left = TreeNode(int(tokens[i]))
                queue.append(node.left)
            i += 1
            if tokens[i] != 'N':
                node.right = TreeNode(int(tokens[i]))
                queue.append(node.right)
            i += 1
        return root
```

**Complexity**
- Time: O(n).
- Space: O(n) — queue holds up to n/2 nodes at the widest level.

**When to use this approach**
- Best when: you prefer iterative solutions or the output format should match LeetCode's level-order representation.
- Avoid when: the DFS approach is simpler and you don't need level-order output.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Preorder DFS | O(n) | O(n) | Simplest code, elegant recursion |
| BFS Level-Order | O(n) | O(n) | Iterative, matches LeetCode format |

## Key Takeaway

A preorder traversal with null markers uniquely determines a binary tree — no second traversal needed (unlike the preorder + inorder reconstruction in problem #105). The key insight for deserialization is using an iterator: each recursive call consumes exactly the right number of tokens because the structure of the recursion mirrors the structure of the tree.

## Related Problems

- [Construct Binary Tree from Preorder and Inorder](../construct-binary-tree-from-preorder-and-inorder/) — #105
- [Binary Tree Level Order Traversal](../binary-tree-level-order-traversal/) — #102
- [Verify Preorder Serialization of a Binary Tree](https://leetcode.com/problems/verify-preorder-serialization-of-a-binary-tree/) — #331
- [Serialize and Deserialize BST](https://leetcode.com/problems/serialize-and-deserialize-bst/) — #449
- [Codec for N-ary Tree](https://leetcode.com/problems/serialize-and-deserialize-n-ary-tree/) — #428
