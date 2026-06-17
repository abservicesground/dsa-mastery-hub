# 15. 3Sum

## Problem Statement

Given an integer array `nums`, find all unique triplets `[nums[i], nums[j], nums[k]]` such that `i != j`, `i != k`, `j != k`, and `nums[i] + nums[j] + nums[k] == 0`.

The solution set must not contain duplicate triplets.

**Constraints:**
- `3 <= nums.length <= 3000`
- `-10^5 <= nums[i] <= 10^5`

## Examples

### Example 1

**Input:** `nums = [-1, 0, 1, 2, -1, -4]`
**Output:** `[[-1, -1, 2], [-1, 0, 1]]`

**Trace (Sort + Two Pointers):**
```
Sorted: [-4, -1, -1, 0, 1, 2]

i=0, nums[i]=-4
  lo=1, hi=5 -> sum = -4 + -1 + 2 = -3 < 0 -> lo++
  lo=2, hi=5 -> sum = -4 + -1 + 2 = -3 < 0 -> lo++
  lo=3, hi=5 -> sum = -4 + 0 + 2 = -2 < 0 -> lo++
  lo=4, hi=5 -> sum = -4 + 1 + 2 = -1 < 0 -> lo++
  lo=5, hi=5 -> stop

i=1, nums[i]=-1
  lo=2, hi=5 -> sum = -1 + -1 + 2 = 0 -> FOUND [-1, -1, 2], lo++, hi--
  lo=3, hi=4 -> sum = -1 + 0 + 1 = 0 -> FOUND [-1, 0, 1], lo++, hi--
  lo=4, hi=3 -> stop

i=2, nums[i]=-1 -> skip (duplicate of nums[1])
i=3, nums[i]=0 -> 0 > 0 is false
  lo=4, hi=5 -> sum = 0 + 1 + 2 = 3 > 0 -> hi--
  lo=4, hi=4 -> stop
i=4, nums[i]=1 -> 1 > 0, break

Result: [[-1, -1, 2], [-1, 0, 1]]
```

### Example 2

**Input:** `nums = [0, 1, 1]`
**Output:** `[]`

**Trace:**
```
Sorted: [0, 1, 1]

i=0, nums[i]=0
  lo=1, hi=2 -> sum = 0 + 1 + 1 = 2 > 0 -> hi--
  lo=1, hi=1 -> stop
i=1, nums[i]=1 -> 1 > 0, break

Result: []
```

### Example 3

**Input:** `nums = [0, 0, 0]`
**Output:** `[[0, 0, 0]]`

**Trace:**
```
Sorted: [0, 0, 0]

i=0, nums[i]=0
  lo=1, hi=2 -> sum = 0 + 0 + 0 = 0 -> FOUND [0, 0, 0], lo++, hi--
  lo=2, hi=1 -> stop

Result: [[0, 0, 0]]
```

## Solutions

### Approach 1 -- Brute Force

**Intuition**

The most straightforward approach: check every possible combination of three elements. Use a set to eliminate duplicate triplets.

**Algorithm**

1. Iterate over all triples `(i, j, k)` where `i < j < k`.
2. If `nums[i] + nums[j] + nums[k] == 0`, add the sorted triplet to a set.
3. Return the set converted to a list.

**Code**

```python
class Solution:
    def threeSum(self, nums):
        n = len(nums)
        result = set()
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    if nums[i] + nums[j] + nums[k] == 0:
                        result.add(tuple(sorted([nums[i], nums[j], nums[k]])))
        return [list(t) for t in result]
```

**Complexity**

- **Time: O(n^3)** -- Three nested loops each iterate up to n times.
- **Space: O(n)** -- The result set can hold at most O(n) unique triplets (bounded by the number of distinct values).

**When to use this approach**

Only suitable for very small inputs or as a correctness reference when testing optimized solutions. Will TLE on LeetCode.

---

### Approach 2 -- Hash Map

**Intuition**

For every pair `(i, j)`, the third value needed is `-(nums[i] + nums[j])`. If we precompute a hash map of value-to-index, we can look up that third value in O(1) instead of scanning with a third loop.

**Algorithm**

1. Build a hash map mapping each value to its index.
2. For every pair `(i, j)`, compute `desired = -nums[i] - nums[j]`.
3. Check if `desired` exists in the map at an index different from both `i` and `j`.
4. Store triplets as sorted tuples in a set to handle duplicates.

**Code**

```python
class Solution:
    def threeSum(self, nums):
        h = {}
        n = len(nums)
        s = set()
        for i, num in enumerate(nums):
            h[num] = i
        for i in range(n):
            for j in range(i + 1, n):
                desired = -nums[i] - nums[j]
                if desired in h and h[desired] != i and h[desired] != j:
                    s.add(tuple(sorted([nums[i], nums[j], desired])))
        return [list(t) for t in s]
```

**Complexity**

- **Time: O(n^2)** -- Two nested loops over n elements; each hash map lookup is O(1) amortized.
- **Space: O(n)** -- The hash map stores up to n entries. The set for deduplication also uses space proportional to the number of unique triplets.

**When to use this approach**

Good when you want an O(n^2) solution without sorting the input (preserving original order matters for some variants). The set-based deduplication is simple but uses extra memory.

---

### Approach 3 -- Sort + Two Pointers

**Intuition**

Sorting the array enables two key optimizations: (1) duplicate elements are adjacent, making them easy to skip, and (2) for a fixed first element, we can find pairs that sum to the required target using two converging pointers in O(n) time.

**Algorithm**

1. Sort `nums`.
2. For each index `i`, skip duplicates (`nums[i] == nums[i-1]`). If `nums[i] > 0`, break early (no three positive numbers sum to zero).
3. Set `lo = i + 1`, `hi = n - 1`. Move pointers inward:
   - If the sum equals zero, record the triplet and skip duplicates on both pointers.
   - If the sum is too small, increment `lo`.
   - If the sum is too large, decrement `hi`.

**Code**

```python
class Solution:
    def threeSum(self, nums):
        nums.sort()
        n = len(nums)
        answer = []
        for i in range(n):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            lo, hi = i + 1, n - 1
            while lo < hi:
                summ = nums[i] + nums[lo] + nums[hi]
                if summ == 0:
                    answer.append([nums[i], nums[lo], nums[hi]])
                    lo, hi = lo + 1, hi - 1
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1
                    while lo < hi and nums[hi] == nums[hi + 1]:
                        hi -= 1
                elif summ < 0:
                    lo += 1
                else:
                    hi -= 1
        return answer
```

**Complexity**

- **Time: O(n^2)** -- Sorting is O(n log n). The outer loop runs n times; the inner two-pointer scan is O(n) per iteration. Total: O(n log n + n^2) = O(n^2).
- **Space: O(n)** -- Python's Timsort uses O(n) auxiliary space. The output list is not counted toward auxiliary space by convention.

**When to use this approach**

The preferred solution for interviews and competitive programming. It avoids the extra space of a hash set for deduplication and handles duplicates cleanly through pointer advancement. This is the optimal approach for this problem.

## Approach Comparison

| Approach | Time | Space | Handles Duplicates | Notes |
|---|---|---|---|---|
| Brute Force | O(n^3) | O(n) | Via set | TLE on LeetCode; useful as correctness baseline |
| Hash Map | O(n^2) | O(n) | Via set | No sorting needed; extra memory for map + set |
| Sort + Two Pointers | O(n^2) | O(n) | Via skip logic | Best in practice; minimal extra space beyond sort |

## Key Takeaway

The two-pointer technique on a sorted array is a powerful pattern for k-sum problems. Sorting costs O(n log n) but pays for itself by enabling O(n) pair-finding and O(1) duplicate skipping. When you see "find groups that sum to a target," consider reducing the problem dimension by one (fix one element, solve a smaller subproblem) and applying two pointers on the sorted remainder.

## Related Problems

- [1. Two Sum](https://leetcode.com/problems/two-sum/) -- The foundation; hash map lookup for complement.
- [16. 3Sum Closest](https://leetcode.com/problems/3sum-closest/) -- Same two-pointer structure, minimize distance instead of finding exact zero.
- [18. 4Sum](https://leetcode.com/problems/4sum/) -- Generalize to four elements; add one more loop layer around the same pattern.
- [167. Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) -- Two pointers on a sorted array; the core subroutine used inside 3Sum.
