# Combination Sum II (LeetCode #40)

## Problem Statement

Given a collection of candidate numbers (may contain duplicates) and a target, find all unique combinations that sum to the target. Each number may be used only once.

**Constraints:**
- 1 ≤ candidates.length ≤ 100
- 1 ≤ candidates[i] ≤ 50
- 1 ≤ target ≤ 30

## Examples

**Example 1:**
```
Input: candidates = [10,1,2,7,6,1,5], target = 8
Output: [[1,1,6],[1,2,5],[1,7],[2,6]]
```

## Solutions

### Approach 1 — Backtracking with Duplicate Skip

**Intuition**
Sort the candidates. Backtrack as in Combination Sum I, but skip duplicates at the same recursion level (i > start and candidates[i] == candidates[i-1]). Each candidate can only be used once, so recurse from i+1.

**Code**
```python
def combinationSum2(self, candidates, target):
    candidates.sort()
    result = []
    def backtrack(start, target, path):
        if target == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > target: break
            if i > start and candidates[i] == candidates[i - 1]: continue
            path.append(candidates[i])
            backtrack(i + 1, target - candidates[i], path)
            path.pop()
    backtrack(0, target, [])
    return result
```

**Complexity**
- Time: O(2ⁿ). Space: O(n) recursion depth.

**When to use this approach**
- Best when: always — same backtracking template with duplicate handling.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Backtrack + Skip | O(2ⁿ) | O(n) | Only approach needed |

## Key Takeaway

This combines two patterns: (1) the combination sum backtracking framework, and (2) the "sort + skip duplicates" technique from Subsets II. Together they handle both the "use each once" and "no duplicate combos" constraints.

## Related Problems

- [Combination Sum](../combination-sum/) — #39 — Unlimited reuse
- [Subsets II](../subsets-ii/) — #90 — Same duplicate skip pattern
- [Combinations](../combinations/) — #77
