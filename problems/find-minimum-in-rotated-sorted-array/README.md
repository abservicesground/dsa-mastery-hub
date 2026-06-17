# 153. Find Minimum in Rotated Sorted Array

## Problem Statement

Given a sorted array of unique integers that has been rotated between `1` and `n` times, find the minimum element. You must write an algorithm that runs in **O(log n)** time.

An array sorted in ascending order `[a[0], a[1], ..., a[n-1]]` is rotated by shifting every element to the right by one index, with the last element wrapping around to the first position. For example, `[0, 1, 2, 4, 5, 6, 7]` might become `[4, 5, 6, 7, 0, 1, 2]` after rotating 4 times.

**Constraints:**
- `1 <= n <= 5000`
- All elements are **unique**
- The array was originally sorted in ascending order, then rotated between `1` and `n` times
- `-5000 <= nums[i] <= 5000`
- **Must achieve O(log n) time complexity**

## Examples

### Example 1

**Input:** `nums = [3, 4, 5, 1, 2]`
**Output:** `1`

**Trace (Binary Search):**
```
Array: [3, 4, 5, 1, 2]
        L        M     R        (left=0, mid=2, right=4)

Step 1: nums[mid]=5 > nums[right]=2
        → minimum is in the RIGHT half (the rotation point is to the right)
        → set left = mid + 1 = 3

Array: [3, 4, 5, 1, 2]
                  L  R           (left=3, mid=3, right=4)
                  M

Step 2: nums[mid]=1 < nums[right]=2
        → minimum is at mid or in the LEFT half
        → set right = mid = 3

left == right == 3 → loop ends, return nums[3] = 1
```

### Example 2

**Input:** `nums = [4, 5, 6, 7, 0, 1, 2]`
**Output:** `0`

**Trace (Binary Search):**
```
Array: [4, 5, 6, 7, 0, 1, 2]
        L           M        R   (left=0, mid=3, right=6)

Step 1: nums[mid]=7 > nums[right]=2
        → rotation point is to the right of mid
        → set left = mid + 1 = 4

Array: [4, 5, 6, 7, 0, 1, 2]
                     L  M     R  (left=4, mid=5, right=6)

Step 2: nums[mid]=1 < nums[right]=2
        → this half is sorted, minimum is at mid or left of mid
        → set right = mid = 5

Array: [4, 5, 6, 7, 0, 1, 2]
                     L  R        (left=4, mid=4, right=5)
                     M

Step 3: nums[mid]=0 < nums[right]=1
        → set right = mid = 4

left == right == 4 → loop ends, return nums[4] = 0
```

### Example 3

**Input:** `nums = [11, 13, 15, 17]`
**Output:** `11`

**Trace (Binary Search):**
```
Array: [11, 13, 15, 17]
         L      M       R       (left=0, mid=1, right=3)

Step 1: nums[mid]=13 < nums[right]=17
        → this half is sorted, minimum could be at mid or earlier
        → set right = mid = 1

Array: [11, 13, 15, 17]
         L   R                  (left=0, mid=0, right=1)
         M

Step 2: nums[mid]=11 < nums[right]=13
        → set right = mid = 0

left == right == 0 → loop ends, return nums[0] = 11
```

This example shows the algorithm also handles the edge case where the array was rotated `n` times (back to original sorted order).

## Solutions

### Approach 1 -- Linear Scan

**Intuition:** The minimum element is simply the smallest value in the array. We can scan every element and track the smallest one seen so far. This ignores the sorted-and-rotated structure entirely, but it is correct and trivial to implement.

**Algorithm:**
1. Initialize `minimum` to the first element.
2. Iterate through the remaining elements, updating `minimum` whenever a smaller value is found.
3. Return `minimum`.

**Code:**
```python
class Solution:
    def findMin(self, nums: list[int]) -> int:
        minimum = nums[0]
        for num in nums:
            minimum = min(minimum, num)
        return minimum
```

**Complexity:**
- **Time: O(n)** -- Every element is visited exactly once. For `n = 5000` this is fast in absolute terms, but the problem explicitly requires O(log n).
- **Space: O(1)** -- Only a single variable `minimum` is used regardless of input size.

**When to use this approach:** Only as a first-pass sanity check or when you are not required to meet the O(log n) constraint. In an interview, mention it briefly to show you understand the problem, then move to binary search. On LeetCode, this solution is accepted (the constraint is small) but does not satisfy the stated O(log n) requirement.

---

### Approach 2 -- Modified Binary Search

**Intuition:** A rotated sorted array consists of two sorted subarrays joined at the rotation point (also called the "inflection point"). The minimum sits exactly at that join. Binary search can find it in O(log n) by deciding which half contains the rotation point at each step.

The key insight is **comparing `nums[mid]` to `nums[right]`** rather than to `nums[left]` or to a fixed target:

- **If `nums[mid] > nums[right]`:** The right half is "broken" -- the rotation point (and therefore the minimum) must lie in `[mid + 1, right]`. The sorted order was violated somewhere between `mid` and `right`. We can safely discard the left half including `mid` itself, because `mid` is clearly not the minimum (it is larger than at least one element to its right).

- **If `nums[mid] < nums[right]`:** The subarray from `mid` to `right` is properly sorted, so the minimum in that range is `nums[mid]`. But there could be an even smaller value to the left of `mid`, so we set `right = mid` (keeping `mid` as a candidate) and search the left half.

- **If `nums[mid] == nums[right]`:** This cannot happen because all elements are unique.

**Why not compare to `nums[left]`?** Comparing `nums[mid]` to `nums[left]` is ambiguous. When `nums[mid] >= nums[left]`, the left half is sorted, but you cannot tell whether the minimum is `nums[left]` itself or somewhere in the right half -- both cases satisfy the same inequality. Comparing to `nums[right]` avoids this ambiguity because it directly tells you whether the right half is sorted or contains the rotation point.

**Algorithm:**
1. Initialize `left = 0` and `right = len(nums) - 1`.
2. While `left < right`:
   - Compute `mid = left + (right - left) // 2`.
   - If `nums[mid] > nums[right]`, set `left = mid + 1` (minimum is strictly to the right of mid).
   - Else, set `right = mid` (minimum is at mid or to its left).
3. When `left == right`, return `nums[left]`.

**Code:**
```python
class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = left + (right - left) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]
```

**Complexity:**
- **Time: O(log n)** -- Each iteration cuts the search space in half. For `n = 5000`, this takes at most ~13 iterations.
- **Space: O(1)** -- Only three integer variables (`left`, `right`, `mid`) are used.

**When to use this approach:** This is the required solution. It satisfies the O(log n) constraint and is the standard technique for any "find a boundary in a rotated sorted array" problem. Use this whenever you have a sorted-and-rotated structure with unique elements.

## Approach Comparison

| Approach | Time | Space | Leverages Sorted Structure | Meets O(log n) Requirement |
|---|---|---|---|---|
| Linear Scan | O(n) | O(1) | No | No |
| Modified Binary Search | O(log n) | O(1) | Yes | Yes |

## Key Takeaway

This problem introduces the **rotated binary search pattern**: when a sorted array is rotated, binary search still works if you choose the right comparison anchor. Comparing `nums[mid]` to `nums[right]` cleanly determines which half contains the rotation point, because the relationship between mid and the right boundary is unambiguous -- if `nums[mid] > nums[right]`, the rotation definitely happened in the right half. This pattern extends directly to searching for specific values in rotated arrays (LeetCode 33) and to arrays with duplicates (LeetCode 154).

## Related Problems

- **33. Search in Rotated Sorted Array** -- Instead of finding the minimum, search for a target value in O(log n). Uses the same rotated binary search structure with an additional comparison to decide which sorted half to search.
- **154. Find Minimum in Rotated Sorted Array II** -- Same problem but elements may have duplicates. When `nums[mid] == nums[right]`, you can only shrink by one (`right -= 1`), making worst case O(n).
- **81. Search in Rotated Sorted Array II** -- Combines rotation with duplicates and target search.
- **852. Peak Index in a Mountain Array** -- Another modified binary search where you compare `nums[mid]` to a neighbor to decide direction.
- **162. Find Peak Element** -- Binary search on an unsorted array by comparing adjacent elements.
