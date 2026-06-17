# Search Insert Position (LeetCode #35)

## Problem Statement

Given a sorted array of distinct integers and a target value, return the index where the target is found. If not found, return the index where it would be inserted to keep the array sorted. The algorithm must run in O(log n) time.

**Constraints:** 1 ≤ nums.length ≤ 10⁴, -10⁴ ≤ nums[i] ≤ 10⁴, nums contains distinct values sorted in ascending order, -10⁴ ≤ target ≤ 10⁴.

## Examples

**Example 1:** `nums = [1,3,5,6], target = 5` → `2` (found at index 2)

**Example 2:** `nums = [1,3,5,6], target = 2` → `1` (would insert between 1 and 3)

**Example 3:** `nums = [1,3,5,6], target = 7` → `4` (would insert at end)

## Solutions

### Approach 1 — Binary Search

**Intuition:** This is the textbook application of binary search. When the target isn't found, the left pointer naturally lands at the correct insertion position because it always moves past elements smaller than the target.

**Algorithm:**
1. Initialize `left = 0`, `right = len(nums) - 1`.
2. While `left <= right`, compute `mid`.
3. If `nums[mid] == target`, return `mid`.
4. If `nums[mid] < target`, move `left = mid + 1`.
5. Otherwise, move `right = mid - 1`.
6. When the loop ends, `left` is the insertion point.

**Code:**
```python
def searchInsert(self, nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return left
```

**Complexity:**
- Time: O(log n) — halves the search space each iteration.
- Space: O(1) — only pointer variables.

**When to use this approach:**
- Best when: O(log n) is required (as stated in the problem).
- Avoid when: Never — this is the optimal and intended approach.

### Approach 2 — Python bisect

**Intuition:** Python's `bisect_left` does exactly what this problem asks — it returns the leftmost position where the target can be inserted to maintain sorted order.

**Algorithm:**
1. Call `bisect_left(nums, target)`.
2. Return the result.

**Code:**
```python
from bisect import bisect_left

def searchInsert(self, nums, target):
    return bisect_left(nums, target)
```

**Complexity:**
- Time: O(log n) — bisect uses binary search internally.
- Space: O(1).

**When to use this approach:**
- Best when: Writing production code where readability matters.
- Avoid when: Interview setting where you need to demonstrate binary search understanding.

## Approach Comparison Table

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Binary Search | O(log n) | O(1) | Interviews, understanding the mechanics |
| Python bisect | O(log n) | O(1) | Production code, conciseness |

## Key Takeaway

This is the most fundamental binary search problem. The key insight is that when binary search terminates without finding the target, the `left` pointer sits at the correct insertion index. This same pattern — "find the leftmost position where a condition holds" — generalizes to all lower-bound binary search problems.

## Related Problems
- [Binary Search](../binary-search/) — #704
- [First Bad Version](../first-bad-version/) — #278
- [Find Minimum in Rotated Sorted Array](../find-minimum-in-rotated-sorted-array/) — #153
- [Search a 2D Matrix](../search-a-2d-matrix/) — #74
