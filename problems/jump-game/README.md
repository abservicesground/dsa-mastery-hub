# Jump Game

**LeetCode #55** | Medium | Array, Dynamic Programming, Greedy

## Problem Statement

You are given an integer array `nums`. You start at the first index, and each element represents your **maximum jump length** from that position. Return `true` if you can reach the last index, or `false` otherwise.

**Constraints:**
- `1 <= nums.length <= 10^4`
- `0 <= nums[i] <= 10^5`

---

## Examples

### Example 1

**Input:** `nums = [2, 3, 1, 1, 4]`
**Output:** `true`

**Trace:**
- Start at index 0 (`nums[0] = 2`). We can jump to index 1 or index 2.
- Jump to index 1 (`nums[1] = 3`). We can jump to index 2, 3, or 4.
- Jump to index 4 — that is the last index.
- One valid path: 0 -> 1 -> 4. Return `true`.

### Example 2

**Input:** `nums = [3, 2, 1, 0, 4]`
**Output:** `false`

**Trace:**
- Start at index 0 (`nums[0] = 3`). We can jump to index 1, 2, or 3.
- Index 1 (`nums[1] = 2`): can reach index 2 or 3 — not index 4.
- Index 2 (`nums[2] = 1`): can reach index 3 — not index 4.
- Index 3 (`nums[3] = 0`): stuck, cannot jump anywhere.
- Every path from index 0 ends up trapped at index 3. Return `false`.

### Example 3

**Input:** `nums = [0]`
**Output:** `true`

**Trace:**
- The array has a single element. We are already at the last index. Return `true`.

---

## Solutions

### Approach 1 — Brute Force Recursion

**Intuition**

Try every possible jump from each position. Starting at index 0, we can jump to any index `i + 1` through `i + nums[i]`. If any branch eventually lands on the last index, return `true`. This explores every path through the array, producing an exponential number of branches because each position fans out up to `nums[i]` recursive calls.

**Algorithm**

1. Define a helper `can_reach(index)` that returns whether we can reach the last index from the given position.
2. Base case: if `index >= len(nums) - 1`, return `true` (we have reached or passed the end).
3. For each jump length from 1 to `nums[index]`, recursively check `can_reach(index + jump)`.
4. If any recursive call returns `true`, propagate `true` upward. Otherwise, return `false`.

**Code**

```python
class Solution:
    def canJump(self, nums: list[int]) -> bool:
        def can_reach(index):
            if index >= len(nums) - 1:
                return True
            for jump in range(1, nums[index] + 1):
                if can_reach(index + jump):
                    return True
            return False

        return can_reach(0)
```

**Complexity**

- **Time: O(max^n)** — In the worst case, each position branches up to `max(nums)` times, and the recursion tree can be `n` levels deep. This is roughly `O(k^n)` where `k` is the maximum element.
- **Space: O(n)** — The recursion stack can be at most `n` frames deep (one per index).

**When to use this approach**

- **Best when:** You need to verify correctness or understand the problem structure. Useful as a starting point before optimizing.
- **Avoid when:** The input is anything beyond trivially small. Even moderate arrays will time out.

---

### Approach 2 — Top-Down Memoization

**Intuition**

The recursive solution revisits the same indices many times. For example, index 3 might be explored from index 0, index 1, and index 2. By caching whether each index can reach the end, we avoid redundant computation. Each index is evaluated at most once, and for each index we try up to `nums[i]` jumps, giving an O(n^2) total.

**Algorithm**

1. Create a memo dictionary mapping each index to `True` (can reach end) or `False` (cannot).
2. Before recursing from an index, check the memo. If the result is cached, return it immediately.
3. Otherwise, try each jump from 1 to `nums[index]`. If any jump leads to a `True` result, cache `True` for this index and return.
4. If no jump works, cache `False` for this index and return.

**Code**

```python
class Solution:
    def canJump(self, nums: list[int]) -> bool:
        memo = {}

        def can_reach(index):
            if index >= len(nums) - 1:
                return True
            if index in memo:
                return memo[index]
            for jump in range(1, nums[index] + 1):
                if can_reach(index + jump):
                    memo[index] = True
                    return True
            memo[index] = False
            return False

        return can_reach(0)
```

**Complexity**

- **Time: O(n^2)** — Each of the `n` indices is computed at most once, and for each index we iterate over up to `n` possible jumps. Total work is bounded by the sum of all `nums[i]`, which is at most `n * max(nums)`, but since reaching beyond the array is capped, the effective bound is O(n^2).
- **Space: O(n)** — The memo dictionary stores up to `n` entries, and the recursion stack is at most `n` frames deep.

**When to use this approach**

- **Best when:** You want a direct optimization of the recursive solution, or the problem has irregular structure that makes greedy hard to prove.
- **Avoid when:** O(n^2) is too slow for the given constraints, or a simpler greedy solution exists (as it does here).

---

### Approach 3 — Greedy from Right

**Intuition**

Instead of exploring paths forward, work backward. Define a "goal" as the position we need to reach — initially the last index. Scan from right to left: if a position can jump to or past the current goal, then that position becomes the new goal. If we shrink the goal all the way back to index 0, the answer is `true`. This works because if position `i` can reach the goal, then anything that can reach `i` can also reach the end — the optimal substructure collapses the problem into a single linear scan.

**Algorithm**

1. Set `goal = len(nums) - 1` (the last index).
2. Iterate `i` from `len(nums) - 2` down to 0:
   - If `i + nums[i] >= goal`, this position can reach the goal. Update `goal = i`.
3. After the loop, return `goal == 0`.

**Code**

```python
class Solution:
    def canJump(self, nums: list[int]) -> bool:
        goal = len(nums) - 1
        for i in range(len(nums) - 2, -1, -1):
            if i + nums[i] >= goal:
                goal = i
        return goal == 0
```

**Complexity**

- **Time: O(n)** — A single pass through the array from right to left, doing constant work per element.
- **Space: O(1)** — Only one variable (`goal`) is maintained.

**When to use this approach**

- **Best when:** You want the optimal solution. This is the cleanest and fastest approach, and the expected answer in interviews.
- **Avoid when:** The problem variant requires tracking *which* path leads to the end (this approach only returns reachability, not the path itself).

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Brute Force Recursion | O(max^n) | O(n) | Understanding the problem structure |
| Top-Down Memoization | O(n^2) | O(n) | Eliminating redundant work from recursion |
| Greedy from Right | O(n) | O(1) | Optimal solution, interview default |

---

## Key Takeaway

Jump Game demonstrates how a **greedy approach can replace dynamic programming** when the problem has the right structure. The recursive and memoized solutions correctly model the problem as "can any path reach the end," but the greedy insight is that we only need to track the *leftmost reachable goal*. When optimal substructure guarantees that reaching an intermediate good position is sufficient to reach the end, there is no need to enumerate paths or cache states — a single backward scan collapses the entire DP table into one variable.

---

## Related Problems

- **[45. Jump Game II](https://leetcode.com/problems/jump-game-ii/)** — Find the *minimum number* of jumps to reach the end. Requires a BFS/greedy approach since simple reachability is not enough.
- **[1306. Jump Game III](https://leetcode.com/problems/jump-game-iii/)** — Jumps are exactly `nums[i]` positions left or right (not up to). Uses BFS/DFS.
- **[1345. Jump Game IV](https://leetcode.com/problems/jump-game-iv/)** — Jump to neighbors or to any index with the same value. BFS on a graph.
- **[1696. Jump Game VI](https://leetcode.com/problems/jump-game-vi/)** — Maximize score with at most `k` jumps. Sliding window DP with a deque.
- **[134. Gas Station](https://leetcode.com/problems/gas-station/)** — Another greedy problem where a single pass replaces brute-force simulation.
