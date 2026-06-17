# Maximum Average Subarray I (LeetCode #643)

## Problem Statement

Given an integer array `nums` and an integer `k`, find a contiguous subarray of length k that has the maximum average value and return it.

**Constraints:**
- n == nums.length
- 1 ≤ k ≤ n ≤ 10⁵
- -10⁴ ≤ nums[i] ≤ 10⁴

## Examples

**Example 1:**
```
Input: nums = [1,12,-5,-6,50,3], k = 4
Output: 12.75
Subarray [12,-5,-6,50] has sum 51, average 51/4 = 12.75.
```

## Solutions

### Approach 1 — Fixed-Size Sliding Window

**Intuition**
Compute the sum of the first k elements. Slide the window by adding the next element and removing the leftmost. Track the maximum sum.

**Code**
```python
def findMaxAverage(self, nums, k):
    window_sum = sum(nums[:k])
    max_sum = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        max_sum = max(max_sum, window_sum)
    return max_sum / k
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: always — this is the standard fixed-size sliding window.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Sliding Window | O(n) | O(1) | Only approach needed |

## Key Takeaway

Fixed-size sliding window is the simplest variant: maintain a window of exactly k elements, slide by one position each step. The update is O(1) — add the incoming element, subtract the outgoing. This pattern applies to all "fixed-size subarray" problems.

## Related Problems

- [Minimum Size Subarray Sum](../minimum-size-subarray-sum/) — #209 — Variable-size window
- [Longest Substring Without Repeating Characters](../longest-substring-without-repeating-characters/) — #3
- [Permutation in String](../permutation-in-string/) — #567 — Fixed window, frequency comparison
- [Maximum Subarray](../maximum-subarray/) — #53
