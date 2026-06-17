# Combinations (LeetCode #77)

## Problem Statement

Given two integers n and k, return all possible combinations of k numbers chosen from the range [1, n]. You may return the answer in any order.

**Constraints:**
- 1 ≤ n ≤ 20
- 1 ≤ k ≤ n

## Examples

**Example 1:**
```
Input: n = 4, k = 2
Output: [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
```

**Example 2:**
```
Input: n = 1, k = 1
Output: [[1]]
```

## Solutions

### Approach 1 — Backtracking

**Intuition**
Build combinations by choosing elements in order (to avoid duplicates). At each step, pick the next number from [start, n] and recurse with k-1 remaining picks. Prune when remaining numbers aren't enough to fill k slots.

**Algorithm**
1. Start with an empty combination and start=1.
2. For each number from start to n, add it and recurse with start=num+1, k-1.
3. When k == 0, add the current combination to results.
4. Prune: if n - start + 1 < k, not enough numbers left — return early.

**Code**
```python
def combine(self, n, k):
    result = []
    def backtrack(start, combo):
        if len(combo) == k:
            result.append(combo[:])
            return
        # Prune: need k - len(combo) more numbers, only n - i + 1 available
        for i in range(start, n - (k - len(combo)) + 2):
            combo.append(i)
            backtrack(i + 1, combo)
            combo.pop()
    backtrack(1, [])
    return result
```

**Complexity**
- Time: O(k × C(n,k)) — C(n,k) combinations, each takes O(k) to copy.
- Space: O(k) recursion depth, not counting output.

**When to use this approach**
- Best when: standard approach. The pruning optimization significantly reduces unnecessary branches.
- Avoid when: `itertools` is acceptable.

---

### Approach 2 — Iterative (Build Up)

**Intuition**
Start with combinations of size 1. To extend each to size i+1, append each valid next number. Continue until size k.

**Code**
```python
def combine(self, n, k):
    combos = [[]]
    for _ in range(k):
        new_combos = []
        for combo in combos:
            start = combo[-1] + 1 if combo else 1
            for num in range(start, n + 1):
                new_combos.append(combo + [num])
        combos = new_combos
    return combos
```

**Complexity**
- Time: O(k × C(n,k)). Space: O(C(n,k)) — all intermediate combinations stored.

**When to use this approach**
- Best when: iterative thinking preferred; no recursion stack.
- Avoid when: memory matters — stores all intermediate states.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Backtracking | O(k·C(n,k)) | O(k) stack | Optimal, with pruning |
| Iterative | O(k·C(n,k)) | O(C(n,k)) | No recursion |

## Key Takeaway

Combinations are a fundamental backtracking pattern: enumerate ordered subsets by always picking the next element from [start, n], ensuring no duplicates. The pruning step — checking if enough elements remain — is critical for efficiency and is a technique that transfers to all subset/combination problems.

## Related Problems

- [Combination Sum](../combination-sum/) — #39 — Elements can be reused
- [Subsets](https://leetcode.com/problems/subsets/) — #78 — All subsets, all sizes
- [Permutations](../permutations/) — #46 — Order matters
- [Letter Combinations of a Phone Number](../letter-combinations-of-a-phone-number/) — #17
- [Generate Parentheses](../generate-parentheses/) — #22
