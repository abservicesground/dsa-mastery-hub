# Majority Element (LeetCode #169)

## Problem Statement

Given an array `nums` of size n, return the majority element — the element that appears more than ⌊n/2⌋ times. The majority element always exists in the input.

**Constraints:**
- n == nums.length
- 1 ≤ n ≤ 5 × 10⁴
- -10⁹ ≤ nums[i] ≤ 10⁹

**Follow-up:** Can you solve in O(n) time and O(1) space?

## Examples

**Example 1:**
```
Input: nums = [3,2,3]
Output: 3 (appears 2 out of 3 times)
```

**Example 2:**
```
Input: nums = [2,2,1,1,1,2,2]
Output: 2 (appears 4 out of 7 times)
```

## Solutions

### Approach 1 — Boyer-Moore Voting Algorithm

**Intuition**
Maintain a candidate and a count. When count reaches 0, switch candidate to the current element. Increment count when the current element matches the candidate, decrement otherwise. The majority element survives because it has more votes than all others combined.

**Algorithm**
1. Initialize candidate = None, count = 0.
2. For each element: if count == 0, set candidate = element. Then +1 if match, -1 if not.
3. Return candidate.

**Code**
```python
def majorityElement(self, nums):
    candidate, count = None, 0
    for num in nums:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1
    return candidate
```

**Complexity**
- Time: O(n) — single pass.
- Space: O(1) — two variables.

**When to use this approach**
- Best when: O(1) space is required. This is the optimal solution.
- Avoid when: the hash map approach is more intuitive for your audience.

---

### Approach 2 — Hash Map Counting

**Intuition**
Count occurrences of each element. Return the one with count > n/2.

**Code**
```python
def majorityElement(self, nums):
    return max(Counter(nums), key=Counter(nums).get)
```

**Complexity**
- Time: O(n). Space: O(n).

**When to use this approach**
- Best when: simplicity; also works when majority threshold differs.
- Avoid when: O(1) space is required.

---

### Approach 3 — Sorting

**Intuition**
After sorting, the majority element must occupy the middle position (index n//2), since it appears more than n/2 times.

**Code**
```python
def majorityElement(self, nums):
    nums.sort()
    return nums[len(nums) // 2]
```

**Complexity**
- Time: O(n log n). Space: O(1) with in-place sort.

**When to use this approach**
- Best when: sorting is already needed for another purpose.
- Avoid when: O(n) time is available.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Boyer-Moore | O(n) | O(1) | Optimal, follow-up answer |
| Hash Map | O(n) | O(n) | Simplest to understand |
| Sorting | O(n log n) | O(1) | When sort is free |

## Key Takeaway

Boyer-Moore Voting is a beautiful algorithm: it solves "find majority element" in O(n) time and O(1) space by exploiting the fact that the majority element's count exceeds all others combined. The intuition is like a "cancellation game" — pair each majority element with a non-majority element, and the majority still has leftovers.

## Related Problems

- [Majority Element II](https://leetcode.com/problems/majority-element-ii/) — #229 — Elements appearing > n/3 times
- [Top K Frequent Elements](../top-k-frequent-elements/) — #347
- [Contains Duplicate](../contains-duplicate/) — #217
- [Single Number](https://leetcode.com/problems/single-number/) — #136
- [Missing Number](../missing-number/) — #268
