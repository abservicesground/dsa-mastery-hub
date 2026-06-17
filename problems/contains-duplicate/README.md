# 217. Contains Duplicate

## Problem Statement

Given an integer array `nums`, return `True` if any value appears at least twice in the array, and `False` if every element is distinct.

**Constraints:**
- `1 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`

## Examples

### Example 1

**Input:** `nums = [1, 2, 3, 1]`
**Output:** `True`

**Trace:** Walk through the array comparing elements. When we reach index 3, we find `nums[3] = 1`, which already appeared at index 0. A duplicate exists, so we return `True`.

### Example 2

**Input:** `nums = [1, 2, 3, 4]`
**Output:** `False`

**Trace:** Every element is unique — 1, 2, 3, 4 are all distinct values. After checking all elements, no duplicates are found, so we return `False`.

### Example 3

**Input:** `nums = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]`
**Output:** `True`

**Trace:** The very first pair `nums[0] = 1` and `nums[1] = 1` is a duplicate. With a hash set approach, we'd insert `1`, then immediately find `1` already in the set on the second element.

## Solutions

### Approach 1 — Brute Force (Nested Loops)

**Intuition:** The most direct translation of the problem: for every element, check whether any later element in the array has the same value. If any pair matches, a duplicate exists.

**Algorithm:**
1. For each index `i` from `0` to `n - 2`, iterate over every index `j` from `i + 1` to `n - 1`.
2. If `nums[i] == nums[j]`, return `True` — we found a duplicate.
3. If no pair matches after all iterations, return `False`.

**Code:**
```python
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] == nums[j]:
                    return True
        return False
```

**Complexity:**
- **Time: O(n^2)** — The outer loop runs `n` times and the inner loop runs up to `n - 1` times for each iteration, giving `n * (n - 1) / 2` comparisons total. This is quadratic.
- **Space: O(1)** — Only a fixed number of variables (`i`, `j`, `n`) are used regardless of input size.

**When to use this approach:** Almost never in practice. It exceeds time limits on LeetCode for the given constraint of `n <= 10^5` (up to ~5 billion comparisons in the worst case). Its only value is as a starting point in an interview to show you understand the problem before optimizing.

---

### Approach 2 — Sorting

**Intuition:** If the array is sorted, any duplicates must be adjacent. Instead of comparing every pair, sort first and then scan neighboring elements with a single pass.

**Algorithm:**
1. Sort the array in-place (or into a copy if mutation is not allowed).
2. Iterate from index `1` to `n - 1`. If `nums[i] == nums[i - 1]`, return `True`.
3. If no adjacent pair matches, return `False`.

**Code:**
```python
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        nums.sort()
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                return True
        return False
```

**Complexity:**
- **Time: O(n log n)** — Dominated by the sort. Python's Timsort is O(n log n) in the worst case. The subsequent linear scan is O(n), which is absorbed by the sort.
- **Space: O(1) auxiliary (in-place sort)** — Python's `list.sort()` uses Timsort, which requires O(n) auxiliary space in the worst case for the merge step. If you use `sorted()` instead, that creates a full copy, costing O(n). For this problem, in-place sort is acceptable since we don't need to preserve the original order.

**When to use this approach:** When you need sub-quadratic time but cannot afford the O(n) extra memory a hash set requires — for example, in embedded systems or memory-constrained environments. Also useful if the array is already nearly sorted (Timsort runs in O(n) on nearly sorted data).

---

### Approach 3 — Hash Set

**Intuition:** A set provides O(1) average-time lookups. As we scan the array, we check whether each element has been seen before. If yes, it's a duplicate. If not, we add it to the set and move on.

**Algorithm:**
1. Initialize an empty set `seen`.
2. For each element `num` in `nums`:
   - If `num` is already in `seen`, return `True`.
   - Otherwise, add `num` to `seen`.
3. If the loop completes without finding a duplicate, return `False`.

**Code:**
```python
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
```

**Complexity:**
- **Time: O(n)** — Each of the `n` elements is processed exactly once. The `in` check and `add` operations on a Python set (hash table) are O(1) amortized. Worst case is O(n) per operation due to hash collisions, but this is extremely rare with Python's hash randomization.
- **Space: O(n)** — In the worst case (all unique elements), the set stores all `n` elements.

**When to use this approach:** This is the default choice for this problem. It handles the maximum constraint of `n = 10^5` comfortably. Prefer this unless you have a specific reason to avoid O(n) extra memory, or unless the problem explicitly forbids extra space.

## Approach Comparison

| Approach | Time | Space | Modifies Input | Early Exit |
|---|---|---|---|---|
| Brute Force | O(n^2) | O(1) | No | Yes (on first duplicate found) |
| Sorting | O(n log n) | O(1)* | Yes | Yes (on first adjacent match) |
| Hash Set | O(n) | O(n) | No | Yes (on first duplicate found) |

\* O(1) auxiliary with in-place sort; O(n) if using `sorted()` to preserve the original array.

## Key Takeaway

This problem is the simplest example of the **frequency counting / seen-set pattern**: when you need to detect or count repeated elements, a hash set (or hash map) turns an O(n^2) all-pairs check into a single O(n) pass. Recognizing this pattern is the foundation for harder problems like Two Sum, Group Anagrams, and Longest Consecutive Sequence.

## Related Problems

- **219. Contains Duplicate II** — Same idea but with a distance constraint on indices (sliding window + hash set).
- **220. Contains Duplicate III** — Extends to a value difference constraint (bucket sort or sorted container).
- **1. Two Sum** — Instead of checking if an element was seen, check if a *complement* was seen (hash map).
- **128. Longest Consecutive Sequence** — Uses a hash set to find sequences in O(n) instead of sorting.
- **49. Group Anagrams** — Uses a hash map with sorted-string keys to group duplicates by structure.
