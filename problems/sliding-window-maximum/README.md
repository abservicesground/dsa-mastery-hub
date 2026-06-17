# Sliding Window Maximum (LeetCode #239)

## Problem Statement

Given an array `nums` and a sliding window of size `k`, return the max value in each window as it slides from left to right.

**Constraints:**
- 1 ≤ nums.length ≤ 10⁵
- -10⁴ ≤ nums[i] ≤ 10⁴
- 1 ≤ k ≤ nums.length

## Examples

**Example 1:**
```
Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
Output: [3,3,5,5,6,7]
```

## Solutions

### Approach 1 — Monotonic Deque

**Intuition**
Maintain a deque of indices in decreasing order of their values. The front is always the max of the current window.

**Code**
```python
def maxSlidingWindow(self, nums, k):
    from collections import deque
    dq = deque()
    result = []
    for i in range(len(nums)):
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result
```

**Complexity**
- Time: O(n). Space: O(k).

## Key Takeaway

The monotonic deque maintains a decreasing sequence. Each element is pushed/popped at most once → O(n) amortized.

## Related Problems

- [Daily Temperatures](../daily-temperatures/) — #739
- [Largest Rectangle in Histogram](../largest-rectangle-in-histogram/) — #84
