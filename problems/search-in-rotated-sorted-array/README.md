# 33. Search in Rotated Sorted Array

> Original baseline solution credit: Gregory Hogg (@gahogg) https://github.com/gahogg/Leetcode-Solutions

## Problem Statement

There is an integer array `nums` sorted in ascending order (with distinct values). Prior to being passed to your function, `nums` is possibly rotated at an unknown pivot index `k` (`1 <= k < nums.length`) such that the resulting array is `[nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]]` (0-indexed).

Given the array `nums` after the possible rotation and an integer `target`, return the index of `target` if it is in `nums`, or `-1` if it is not.

You must write an algorithm with `O(log n)` runtime complexity.

**Constraints:**
- `1 <= nums.length <= 5000`
- `-10^4 <= nums[i] <= 10^4`
- All values of `nums` are unique
- `nums` is an ascending array that is possibly rotated

## Examples

### Example 1
```
Input: nums = [4,5,6,7,0,1,2], target = 0
Output: 4
Explanation: The array was rotated at index 4. Target 0 is at index 4.
```

### Example 2
```
Input: nums = [4,5,6,7,0,1,2], target = 3
Output: -1
Explanation: 3 is not in the array.
```

### Example 3
```
Input: nums = [1], target = 0
Output: -1
Explanation: Single-element array does not contain the target.
```

### Example 4
```
Input: nums = [3,1], target = 1
Output: 1
Explanation: Array rotated once. Target 1 is at index 1.
```

## Solutions

### Approach 1: Two-Pass — Find Pivot, Then Binary Search

**Intuition:**
A rotated sorted array is really two sorted subarrays joined at a pivot. If we find the pivot (the index of the minimum element), we know exactly which half the target belongs to, and we can run a standard binary search on that half.

**Algorithm:**
1. **Find the pivot:** Use binary search to locate the index of the minimum element. Compare `nums[mid]` with `nums[right]`:
   - If `nums[mid] > nums[right]`, the minimum is in the right half.
   - Otherwise, the minimum is in the left half (including `mid`).
2. **Determine which half to search:** If `target` falls in the range `[nums[pivot], nums[n-1]]`, search the right sorted half; otherwise search the left sorted half.
3. **Standard binary search** on the chosen half.

**Complexity:**
- Time: `O(log n)` — two binary searches, each `O(log n)`.
- Space: `O(1)` — only a few pointer variables.

**When to use:**
When you want a clear, easy-to-reason-about solution. The two-pass structure makes each step simple and independently testable.

---

### Approach 2: One-Pass Modified Binary Search

**Intuition:**
Instead of finding the pivot first, we can handle the rotation directly within a single binary search. At each step, we determine which half of the array is sorted (at least one half always is), then check whether the target lies within that sorted half to decide which way to go.

**Algorithm:**
1. Initialize `left = 0`, `right = len(nums) - 1`.
2. While `left <= right`:
   - Compute `mid = (left + right) // 2`.
   - If `nums[mid] == target`, return `mid`.
   - **If the left half is sorted** (`nums[left] <= nums[mid]`):
     - If `nums[left] <= target < nums[mid]`, search left: `right = mid - 1`.
     - Otherwise, search right: `left = mid + 1`.
   - **Else the right half is sorted:**
     - If `nums[mid] < target <= nums[right]`, search right: `left = mid + 1`.
     - Otherwise, search left: `right = mid - 1`.
3. Return `-1` if not found.

**Complexity:**
- Time: `O(log n)` — single binary search pass.
- Space: `O(1)` — only pointer variables.

**When to use:**
The preferred approach in interviews. It is more elegant, avoids a separate pivot-finding step, and handles edge cases (no rotation, single element) naturally.

## Comparison Table

| Approach | Time | Space | Passes | Notes |
|---|---|---|---|---|
| Two-Pass (Find Pivot + Binary Search) | O(log n) | O(1) | 2 | Easier to understand and debug |
| One-Pass Modified Binary Search | O(log n) | O(1) | 1 | More elegant; preferred in interviews |

## Key Takeaway

**Identify the sorted half.** In any rotated sorted array problem, at least one half of the array around `mid` is always sorted. By checking which half is sorted and whether the target falls within that sorted range, you can eliminate half the search space at each step — preserving `O(log n)` performance. This "which half is sorted?" pattern is the core technique for all rotated-array binary search variants.

## Related Problems

- [81. Search in Rotated Sorted Array II](https://leetcode.com/problems/search-in-rotated-sorted-array-ii/) — duplicates allowed, worst case O(n)
- [153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) — the pivot-finding step isolated as its own problem
- [154. Find Minimum in Rotated Sorted Array II](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array-ii/) — with duplicates
- [852. Peak Index in a Mountain Array](https://leetcode.com/problems/peak-index-in-a-mountain-array/) — another modified binary search pattern
