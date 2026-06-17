# Running Sum of 1d Array (LeetCode #1480)

## Problem Statement

Given an array `nums`, return the running sum where `runningSum[i] = sum(nums[0]...nums[i])`.

**Constraints:**
- 1 ≤ nums.length ≤ 1000
- -10⁶ ≤ nums[i] ≤ 10⁶

## Examples

**Example 1:**
```
Input: nums = [1,2,3,4]
Output: [1,3,6,10]
Running sums: [1, 1+2, 1+2+3, 1+2+3+4]
```

## Solutions

### Approach 1 — In-Place Prefix Sum

**Intuition**
Each element becomes the sum of itself and all previous elements. Simply accumulate by adding the previous element to the current one.

**Code**
```python
def runningSum(self, nums):
    for i in range(1, len(nums)):
        nums[i] += nums[i - 1]
    return nums
```

**Complexity**
- Time: O(n). Space: O(1) — modifies in place.

**When to use this approach**
- Best when: always — simplest and optimal.

---

### Approach 2 — itertools.accumulate

**Intuition**
Python's accumulate function computes prefix sums directly.

**Code**
```python
def runningSum(self, nums):
    from itertools import accumulate
    return list(accumulate(nums))
```

**Complexity**
- Time: O(n). Space: O(n) — new list.

**When to use this approach**
- Best when: functional style preferred.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| In-Place | O(n) | O(1) | Optimal |
| accumulate | O(n) | O(n) | Pythonic |

## Key Takeaway

Prefix sums are one of the most versatile preprocessing techniques in DSA. This problem is the simplest prefix sum — once computed, you can answer any range sum query in O(1). The technique extends to 2D prefix sums for submatrix queries.

## Related Problems

- [Maximum Subarray](../maximum-subarray/) — #53 — Uses prefix sum concept
- [Minimum Size Subarray Sum](../minimum-size-subarray-sum/) — #209
- [Product of Array Except Self](../product-of-array-except-self/) — #238
