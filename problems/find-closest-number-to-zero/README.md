# Find Closest Number to Zero (LeetCode #2239)

## Problem Statement

Given an integer array `nums`, return the number with the value closest to 0. If there are multiple answers, return the one with the largest value.

**Constraints:**
- 1 ≤ nums.length ≤ 1000
- -10⁵ ≤ nums[i] ≤ 10⁵

## Examples

**Example 1:**
```
Input: nums = [-4,-2,1,4,8]
Output: 1
|1| = 1 and |-2| = 2, so 1 is closer to 0.
```

**Example 2:**
```
Input: nums = [2,-1,1]
Output: 1
Both -1 and 1 have distance 1. Return 1 (larger value).
```

## Solutions

### Approach 1 — Linear Scan with Custom Comparison

**Intuition**
Track the closest number. Compare by absolute value; on ties, prefer the positive one (larger value).

**Code**
```python
def findClosestNumber(self, nums):
    closest = nums[0]
    for num in nums:
        if abs(num) < abs(closest) or (abs(num) == abs(closest) and num > closest):
            closest = num
    return closest
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: always — simple linear scan.

---

### Approach 2 — Sort by Custom Key

**Intuition**
Sort by (abs(x), -x) and return the first element. The tie-breaker -x ensures the positive value comes first.

**Code**
```python
def findClosestNumber(self, nums):
    return min(nums, key=lambda x: (abs(x), -x))
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: one-liner, Pythonic.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Linear Scan | O(n) | O(1) | Explicit logic |
| min with key | O(n) | O(1) | Python one-liner |

## Key Takeaway

Custom comparisons using tuples as sort/min keys is a powerful Python technique. The tuple (abs(x), -x) encodes both the primary criterion (distance to zero) and the tiebreaker (prefer larger value) in a single expression.

## Related Problems

- [Contains Duplicate](../contains-duplicate/) — #217
- [Majority Element](../majority-element/) — #169
- [Two Sum](../two-sum/) — #1
