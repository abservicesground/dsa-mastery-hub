# Binary Tree Maximum Path Sum (LeetCode #124)

## Problem Statement

A path in a binary tree is a sequence of nodes where each pair of adjacent nodes has an edge connecting them. A node can only appear in the path at most once. The path does not need to pass through the root.

The path sum is the sum of the node values in the path. Given the root of a binary tree, return the maximum path sum of any non-empty path.

**Constraints:**
- 1 ≤ number of nodes ≤ 3 × 10⁴
- -1000 ≤ Node.val ≤ 1000

## Examples

**Example 1:**
```
Input: root = [1,2,3]
        1
       / \
      2   3
Output: 6

Path: 2 → 1 → 3. Sum = 2 + 1 + 3 = 6.
```

**Example 2:**
```
Input: root = [-10,9,20,null,null,15,7]
       -10
       / \
      9  20
        /  \
       15   7
Output: 42

Path: 15 → 20 → 7. Sum = 15 + 20 + 7 = 42.
(Going through -10 would reduce the sum.)
```

## Solutions

### Approach 1 — DFS with Global Max

**Intuition**
At each node, we make two decisions: (1) what's the max path sum where this node is the "turning point" (highest node in the path, using both left and right branches), and (2) what's the max gain we can offer to the parent (can only extend in one direction — left or right, not both).

We track a global maximum for decision (1), and return the single-direction gain for decision (2). Clamping subtree gains to 0 ensures we never take a negative-sum branch.

**Algorithm**
1. DFS through the tree. At each node:
   a. Recursively get max gain from left and right subtrees (clamped to 0).
   b. Compute path through this node = val + left_gain + right_gain.
   c. Update global max with this path sum.
   d. Return val + max(left_gain, right_gain) to the parent.
2. Return the global max.

**Code**
```python
def maxPathSum(self, root):
    self.max_sum = float('-inf')

    def max_gain(node):
        if not node:
            return 0
        left_gain = max(0, max_gain(node.left))
        right_gain = max(0, max_gain(node.right))
        self.max_sum = max(self.max_sum, node.val + left_gain + right_gain)
        return node.val + max(left_gain, right_gain)

    max_gain(root)
    return self.max_sum
```

**Complexity**
- Time: O(n) — visit each node exactly once.
- Space: O(h) — recursion stack, where h is tree height. O(log n) for balanced, O(n) for skewed.

**When to use this approach**
- Best when: this is the standard approach — clean, optimal, and the one interviewers expect.
- Avoid when: you're uncomfortable with instance variables (use Approach 2 with a list instead).

---

### Approach 2 — DFS without Instance Variable

**Intuition**
Same algorithm but uses a mutable list `result = [float('-inf')]` instead of `self.max_sum` to avoid instance variable mutation. Functionally identical.

**Algorithm**
Same as Approach 1, but the global max is stored in a list to allow mutation inside the nested function.

**Code**
```python
def maxPathSum(self, root):
    result = [float('-inf')]

    def dfs(node):
        if not node:
            return 0
        left = max(0, dfs(node.left))
        right = max(0, dfs(node.right))
        result[0] = max(result[0], node.val + left + right)
        return node.val + max(left, right)

    dfs(root)
    return result[0]
```

**Complexity**
- Time: O(n).
- Space: O(h).

**When to use this approach**
- Best when: you prefer using closures over instance variables.
- Avoid when: the instance variable version is clearer for your coding style.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| DFS with self.max_sum | O(n) | O(h) | Standard, clean interview solution |
| DFS with list closure | O(n) | O(h) | Avoiding instance variables |

## Key Takeaway

The core insight is separating two concerns at each node: "what's the best path through me?" (update global max, can use both branches) vs. "what's the best I can offer my parent?" (return single-branch max). Clamping subtree gains to 0 elegantly handles the "don't take negative paths" logic. This pattern — computing a global property while returning a local property — appears in many tree problems (diameter, longest path, etc.).

## Related Problems

- [Diameter of Binary Tree](../diameter-of-binary-tree/) — #543 — Same DFS pattern, tracking global max
- [Longest Univalue Path](https://leetcode.com/problems/longest-univalue-path/) — #687
- [Maximum Depth of Binary Tree](../maximum-depth-of-binary-tree/) — #104 — Simpler recursive tree traversal
- [Path Sum](https://leetcode.com/problems/path-sum/) — #112
- [Sum Root to Leaf Numbers](https://leetcode.com/problems/sum-root-to-leaf-numbers/) — #129
