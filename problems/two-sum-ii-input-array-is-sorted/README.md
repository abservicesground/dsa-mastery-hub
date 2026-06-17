# Two Sum II - Input Array Is Sorted (LeetCode #167)

## Problem Statement

Given a 1-indexed sorted array `numbers`, find two numbers that add up to `target`. Return their indices [index1, index2] where 1 ≤ index1 < index2 ≤ numbers.length.

**Constraints:**
- 2 ≤ numbers.length ≤ 3 × 10⁴
- -1000 ≤ numbers[i] ≤ 1000
- numbers is sorted in non-decreasing order
- Exactly one solution exists

## Examples

**Example 1:**
```
Input: numbers = [2,7,11,15], target = 9
Output: [1,2]
```

## Solutions

### Approach 1 — Two Pointers

**Intuition**
Since the array is sorted, use two pointers at each end. If the sum is too large, move the right pointer left. If too small, move the left pointer right.

**Code**
```python
def twoSum(self, numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        elif total < target:
            left += 1
        else:
            right -= 1
    return []
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: input is sorted — O(1) space advantage over hash map.

---

### Approach 2 — Binary Search

**Intuition**
For each element, binary search for `target - element` in the remaining array.

**Code**
```python
def twoSum(self, numbers, target):
    for i in range(len(numbers)):
        complement = target - numbers[i]
        lo, hi = i + 1, len(numbers) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if numbers[mid] == complement:
                return [i + 1, mid + 1]
            elif numbers[mid] < complement:
                lo = mid + 1
            else:
                hi = mid - 1
    return []
```

**Complexity**
- Time: O(n log n). Space: O(1).

**When to use this approach**
- Avoid when: two pointers is simpler and faster.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Two Pointers | O(n) | O(1) | Optimal |
| Binary Search | O(n log n) | O(1) | Practice |

## Key Takeaway

When the array is sorted, two pointers from both ends is the go-to technique for pair-sum problems. The sorted invariant guarantees that narrowing from either end converges to the answer.

## Related Problems

- [Two Sum](../two-sum/) — #1 — Unsorted version
- [3Sum](../three-sum/) — #15 — Extends two pointers
- [3Sum Closest](../three-sum-closest/) — #16
- [Container With Most Water](../container-with-most-water/) — #11
