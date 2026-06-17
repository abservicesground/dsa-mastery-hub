# Two Sum

**LeetCode #1** | Easy | Array, Hash Table

## Problem Statement

Given an array of integers `nums` and an integer `target`, find the indices of the two numbers that add up to `target`. Return them as a list of two indices.

You may assume that each input has **exactly one solution**, and you **cannot use the same element twice** (i.e., the two indices must be different).

The answer can be returned in any order.

**Constraints:**
- `2 <= nums.length <= 10^4`
- `-10^9 <= nums[i] <= 10^9`
- `-10^9 <= target <= 10^9`
- Exactly one valid answer exists.

---

## Examples

### Example 1

**Input:** `nums = [2, 7, 11, 15]`, `target = 9`
**Output:** `[0, 1]`

**Trace:**
- We need two numbers that sum to 9.
- Check `nums[0] + nums[1]` = 2 + 7 = 9. Match found.
- Return indices `[0, 1]`.

### Example 2

**Input:** `nums = [3, 2, 4]`, `target = 6`
**Output:** `[1, 2]`

**Trace:**
- We need two numbers that sum to 6.
- `nums[0] + nums[1]` = 3 + 2 = 5. No match.
- `nums[0] + nums[2]` = 3 + 4 = 7. No match.
- `nums[1] + nums[2]` = 2 + 4 = 6. Match found.
- Return indices `[1, 2]`.

### Example 3

**Input:** `nums = [3, 3]`, `target = 6`
**Output:** `[0, 1]`

**Trace:**
- Both elements are 3, and 3 + 3 = 6.
- Since the problem guarantees different indices, `[0, 1]` is valid.

---

## Solutions

### Approach 1 — Brute Force (Nested Loops)

**Intuition**

The simplest way to find a pair that sums to the target is to try every possible pair. For each element, scan the rest of the array to see if its complement exists. This requires no extra data structures and works correctly in all cases, but it checks up to n*(n-1)/2 pairs, which is slow for large inputs.

**Algorithm**

1. Iterate index `i` from `0` to `n - 1`.
2. For each `i`, iterate index `j` from `i + 1` to `n - 1` (starting after `i` avoids duplicate pairs and self-pairing).
3. If `nums[i] + nums[j] == target`, return `[i, j]`.

**Code**

```python
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):  # start at i+1 to avoid using same index twice
                if nums[i] + nums[j] == target:
                    return [i, j]
```

**Complexity**

- **Time: O(n^2)** — Two nested loops each run up to n iterations, giving n*(n-1)/2 comparisons in the worst case.
- **Space: O(1)** — Only a constant number of variables are used regardless of input size.

**When to use this approach**

- **Best when:** The input is very small (n < 100), or you need a quick, easy-to-verify solution during debugging.
- **Avoid when:** n is large (thousands or more). The quadratic time will be too slow for competitive programming time limits.

---

### Approach 2 — Sorting + Two Pointers

**Intuition**

If the array were sorted, we could use two pointers — one at the start and one at the end — and walk them inward. When the sum is too small, move the left pointer right (to increase the sum); when too large, move the right pointer left (to decrease it). The catch is that sorting destroys the original indices, so we must save them before sorting.

**Algorithm**

1. Create a list of `(value, original_index)` pairs to preserve the original positions.
2. Sort this list by value.
3. Place pointer `left` at index 0 and `right` at the last index.
4. While `left < right`:
   - Compute `current_sum = sorted_nums[left].value + sorted_nums[right].value`.
   - If `current_sum == target`, return the two original indices.
   - If `current_sum < target`, increment `left` (we need a larger value).
   - If `current_sum > target`, decrement `right` (we need a smaller value).

**Code**

```python
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Pair each value with its original index before sorting
        indexed_nums = [(value, idx) for idx, value in enumerate(nums)]
        indexed_nums.sort(key=lambda pair: pair[0])  # sort by value

        left, right = 0, len(indexed_nums) - 1

        while left < right:
            current_sum = indexed_nums[left][0] + indexed_nums[right][0]

            if current_sum == target:
                return [indexed_nums[left][1], indexed_nums[right][1]]
            elif current_sum < target:
                left += 1   # need a larger sum, so advance left pointer
            else:
                right -= 1  # need a smaller sum, so retreat right pointer
```

**Complexity**

- **Time: O(n log n)** — Sorting dominates at O(n log n). The two-pointer scan is O(n), which is absorbed by the sort.
- **Space: O(n)** — The `indexed_nums` list stores n pairs to preserve original indices.

**When to use this approach**

- **Best when:** The array is already sorted or nearly sorted (sort cost is minimal), or when you need to find *all* pairs summing to a target (the two-pointer pattern extends naturally to that).
- **Avoid when:** You need better than O(n log n) time, or the problem specifically requires O(1) extra space and you cannot afford the index-tracking list.

---

### Approach 3 — Hash Map (One-Pass)

**Intuition**

Instead of searching for the complement by scanning the array, store each number's index in a hash map as you go. For each element `x`, compute its complement `target - x` and check if that complement is already in the map. If yes, you've found the pair. If no, add `x` to the map and move on. This trades space for time — one pass through the array, one lookup per element.

**Algorithm**

1. Create an empty hash map `seen` that maps values to their indices.
2. Iterate through the array with index `i` and value `num`:
   - Compute `complement = target - num`.
   - If `complement` exists in `seen`, return `[i, seen[complement]]`.
   - Otherwise, store `seen[num] = i`.
3. The problem guarantees a solution exists, so we will always return inside the loop.

**Code**

```python
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}  # maps value -> index for elements we've already visited

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [i, seen[complement]]  # found the pair

            seen[num] = i  # record this value's index for future lookups
```

**Complexity**

- **Time: O(n)** — A single pass through the array, and each hash map lookup/insert is O(1) on average.
- **Space: O(n)** — In the worst case, every element is stored in the hash map before the pair is found.

**When to use this approach**

- **Best when:** You want the fastest possible solution. This is the go-to approach for any "find a pair with a given sum" problem when indices matter.
- **Avoid when:** Memory is extremely constrained and n is huge. In practice, O(n) space is almost always acceptable for n <= 10^4.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Brute Force | O(n^2) | O(1) | Tiny inputs, quick prototyping |
| Sorting + Two Pointers | O(n log n) | O(n) | Already-sorted data, finding all pairs |
| Hash Map (One-Pass) | O(n) | O(n) | General case, interview default |

---

## Key Takeaway

Two Sum is the canonical example of the **complement lookup** pattern: instead of searching for a partner by scanning, precompute what you need (`target - current`) and look it up in a hash map. This technique — "for each element, check if its complement already exists" — generalizes to many problems involving pairs, sums, and differences. Reaching for a hash map to turn an O(n^2) search into O(n) is one of the most frequently useful moves in algorithm design.

---

## Related Problems

- **[15. 3Sum](https://leetcode.com/problems/3sum/)** — Extends two-sum with a sorted array + two pointers for the inner pair.
- **[167. Two Sum II (Sorted Array)](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)** — Input is pre-sorted, making the two-pointer approach optimal without index tracking.
- **[560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)** — Uses the same hash map complement pattern with prefix sums.
- **[1. Two Sum variants: 170. Two Sum III](https://leetcode.com/problems/two-sum-iii-data-structure-design/)** — Design a data structure supporting add and find-pair operations.
- **[653. Two Sum IV (BST)](https://leetcode.com/problems/two-sum-iv-input-is-a-bst/)** — Applies the complement lookup to a binary search tree traversal.
