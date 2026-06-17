# Jump Game II (LeetCode #45)

## Problem Statement

Given a 0-indexed array of non-negative integers `nums` where `nums[i]` represents the maximum jump length from position i, return the minimum number of jumps to reach `nums[n - 1]`. You can always reach the last index.

**Constraints:**
- 1 ≤ nums.length ≤ 10⁴
- 0 ≤ nums[i] ≤ 1000
- It's guaranteed you can reach nums[n - 1]

## Examples

**Example 1:**
```
Input: nums = [2,3,1,1,4]
Output: 2
Jump 1: index 0 → index 1 (value 3)
Jump 2: index 1 → index 4 (end)
```

**Example 2:**
```
Input: nums = [2,3,0,1,4]
Output: 2
```

## Solutions

### Approach 1 — Greedy (BFS-style)

**Intuition**
Think of it as BFS by levels. Each "level" is a jump. From the current range of reachable positions, find the farthest position the next jump can reach. When the current range is exhausted, increment jumps and expand to the next range.

**Algorithm**
1. Maintain `left` and `right` pointers defining the current jump range.
2. For each range, find the farthest index reachable from any position in [left, right].
3. Set left = right + 1, right = farthest, increment jumps.
4. Stop when right ≥ n - 1.

**Code**
```python
def jump(self, nums):
    jumps = 0
    left = right = 0
    while right < len(nums) - 1:
        farthest = 0
        for i in range(left, right + 1):
            farthest = max(farthest, i + nums[i])
        left = right + 1
        right = farthest
        jumps += 1
    return jumps
```

**Complexity**
- Time: O(n) — each index visited at most once across all ranges.
- Space: O(1) — three variables.

**When to use this approach**
- Best when: optimal solution needed. This is the standard greedy approach.
- Avoid when: you want a simpler mental model (DP is easier to reason about).

---

### Approach 2 — Greedy (Single Pass)

**Intuition**
Track `current_end` (farthest reachable without another jump) and `farthest` (farthest reachable with one more jump). When you reach `current_end`, you must jump — increment count and extend to `farthest`.

**Code**
```python
def jump(self, nums):
    jumps = 0
    current_end = 0
    farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            jumps += 1
            current_end = farthest
    return jumps
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: cleanest single-pass implementation.
- Avoid when: BFS-style is more intuitive for explaining.

---

### Approach 3 — Dynamic Programming

**Intuition**
dp[i] = minimum jumps to reach index i. For each index, update all reachable positions.

**Code**
```python
def jump(self, nums):
    n = len(nums)
    dp = [float('inf')] * n
    dp[0] = 0
    for i in range(n):
        for j in range(i + 1, min(n, i + nums[i] + 1)):
            dp[j] = min(dp[j], dp[i] + 1)
    return dp[-1]
```

**Complexity**
- Time: O(n²) in worst case. Space: O(n).

**When to use this approach**
- Best when: learning DP; easier to prove correctness.
- Avoid when: n can be large — greedy is strictly better here.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Greedy (BFS) | O(n) | O(1) | Clear range-based reasoning |
| Greedy (Single Pass) | O(n) | O(1) | Cleanest implementation |
| DP | O(n²) | O(n) | Learning, correctness proof |

## Key Takeaway

Jump Game II shows how greedy thinking (always extend to the farthest reachable point) naturally yields the minimum jumps — it's essentially BFS on an implicit graph where each index connects to all positions within its jump range. The "level" of BFS equals the number of jumps.

## Related Problems

- [Jump Game](../jump-game/) — #55 — Can you reach the end at all?
- [Jump Game III](https://leetcode.com/problems/jump-game-iii/) — #1306
- [Frog Jump](https://leetcode.com/problems/frog-jump/) — #403
- [Minimum Number of Taps](https://leetcode.com/problems/minimum-number-of-taps-to-open-to-water-a-garden/) — #1326
