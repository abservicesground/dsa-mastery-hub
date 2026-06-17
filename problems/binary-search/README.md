# Binary Search

**LeetCode #704** | Easy | Array, Binary Search

## Problem Statement

Given a sorted array of integers `nums` (in ascending order) and an integer `target`, write a function that searches for `target` in `nums`. If `target` exists in the array, return its index. Otherwise, return `-1`.

All values in `nums` are **unique**, and the array is sorted in **ascending order**.

**Constraints:**
- `1 <= nums.length <= 10^4`
- `-10^4 <= nums[i] <= 10^4`
- All values in `nums` are unique.
- `nums` is sorted in ascending order.
- `-10^4 <= target <= 10^4`

---

## Examples

### Example 1

**Input:** `nums = [-1, 0, 3, 5, 9, 12]`, `target = 9`
**Output:** `4`

**Trace:**
- Array is sorted. We want to find 9.
- Start: `left = 0`, `right = 5`.
- Iteration 1: `mid = (0 + 5) // 2 = 2`. `nums[2] = 3`. Since `3 < 9`, search the right half: `left = 3`.
- Iteration 2: `mid = (3 + 5) // 2 = 4`. `nums[4] = 9`. Since `9 == 9`, return `4`.

### Example 2

**Input:** `nums = [-1, 0, 3, 5, 9, 12]`, `target = 2`
**Output:** `-1`

**Trace:**
- Array is sorted. We want to find 2.
- Start: `left = 0`, `right = 5`.
- Iteration 1: `mid = (0 + 5) // 2 = 2`. `nums[2] = 3`. Since `3 > 2`, search the left half: `right = 1`.
- Iteration 2: `mid = (0 + 1) // 2 = 0`. `nums[0] = -1`. Since `-1 < 2`, search the right half: `left = 1`.
- Iteration 3: `mid = (1 + 1) // 2 = 1`. `nums[1] = 0`. Since `0 < 2`, search the right half: `left = 2`.
- Now `left > right` (2 > 1), so the loop ends. Target not found, return `-1`.

### Example 3

**Input:** `nums = [5]`, `target = 5`
**Output:** `0`

**Trace:**
- Single-element array. `left = 0`, `right = 0`.
- Iteration 1: `mid = 0`. `nums[0] = 5 == 5`. Return `0`.

---

## Solutions

### Approach 1 — Linear Scan

**Intuition**

The most straightforward approach is to walk through every element in the array and check if it equals the target. This ignores the sorted property entirely but is simple to implement and always correct. It serves as a useful baseline for understanding why binary search is an improvement.

**Algorithm**

1. Iterate through each index `i` from `0` to `n - 1`.
2. If `nums[i] == target`, return `i`.
3. If the loop finishes without finding the target, return `-1`.

**Code**

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        for i in range(len(nums)):
            if nums[i] == target:
                return i
        return -1
```

**Complexity**

- **Time: O(n)** — In the worst case, every element is examined (target is the last element or absent).
- **Space: O(1)** — Only a loop variable is used regardless of input size.

**When to use this approach**

- **Best when:** The array is very small, the array is unsorted, or you need a quick sanity-check solution.
- **Avoid when:** The array is sorted and large. A linear scan wastes the sorted property and is needlessly slow compared to binary search.

---

### Approach 2 — Binary Search (Iterative)

**Intuition**

When an array is sorted, we can eliminate half of the remaining elements with each comparison. Start with a search range covering the entire array. Compare the middle element to the target: if it matches, we are done; if the target is smaller, discard the right half; if the target is larger, discard the left half. Each step halves the search space, giving logarithmic time.

**Algorithm**

1. Initialize `left = 0` and `right = len(nums) - 1`.
2. While `left <= right`:
   - Compute `mid = left + (right - left) // 2` (avoids integer overflow in other languages).
   - If `nums[mid] == target`, return `mid`.
   - If `nums[mid] < target`, set `left = mid + 1` (target is in the right half).
   - If `nums[mid] > target`, set `right = mid - 1` (target is in the left half).
3. If the loop exits without returning, the target is not present. Return `-1`.

**Code**

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2  # safe midpoint calculation

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1   # discard left half including mid
            else:
                right = mid - 1  # discard right half including mid

        return -1
```

**Complexity**

- **Time: O(log n)** — Each iteration halves the search space. For n = 10,000, at most ~14 comparisons are needed.
- **Space: O(1)** — Only three variables (`left`, `right`, `mid`) are used regardless of input size.

**When to use this approach**

- **Best when:** The input is sorted and you need to find a single element efficiently. This is the standard technique for any "search in sorted array" problem.
- **Avoid when:** The array is unsorted (you would need to sort first at O(n log n) cost, which may negate the benefit), or you need to find *all* occurrences rather than just one.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Linear Scan | O(n) | O(1) | Unsorted arrays, tiny inputs, quick verification |
| Binary Search (Iterative) | O(log n) | O(1) | Sorted arrays, large inputs, interview default |

---

## Key Takeaway

Binary Search is the foundational divide-and-conquer search technique: by repeatedly halving the search space, it reduces a linear-time scan to logarithmic time. The key requirement is that the data must be **sorted** (or otherwise have a monotonic property that lets you decide which half to discard). Mastering the basic template here — maintaining `left` and `right` bounds, computing a safe midpoint, and adjusting the correct boundary — is essential because dozens of harder problems (finding insertion points, search in rotated arrays, minimizing/maximizing with binary search on answer) build directly on this pattern.

---

## Related Problems

- **[35. Search Insert Position](https://leetcode.com/problems/search-insert-position/)** — Binary search variant that returns where the target would be inserted if not found.
- **[33. Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/)** — Applies binary search to an array that has been rotated, requiring extra logic to identify the sorted half.
- **[34. Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)** — Uses two binary searches to find the leftmost and rightmost occurrence.
- **[278. First Bad Version](https://leetcode.com/problems/first-bad-version/)** — Binary search on a boolean predicate to find the transition point.
- **[153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)** — Binary search to locate the pivot in a rotated array.
