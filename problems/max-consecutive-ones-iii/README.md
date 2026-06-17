# Max Consecutive Ones III (LeetCode #1004)

## Problem Statement

Given a binary array `nums` and an integer `k`, return the maximum number of consecutive 1s in the array if you can flip at most k 0s.

**Constraints:**
- 1 ≤ nums.length ≤ 10⁵
- nums[i] is 0 or 1
- 0 ≤ k ≤ nums.length

## Examples

**Example 1:**
```
Input: nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
Output: 6
Flip the two 0s at indices 5 and 10: [1,1,1,0,0,1,1,1,1,1,1] → longest run of 6.
Actually: window [0,0,1,1,1,1,0] with indices 3-10, flipping 0s at 3,4 → 6 ones at indices 5-10.
```

## Solutions

### Approach 1 — Sliding Window

**Intuition**
Maintain a window where we've flipped at most k zeros. Expand right; when zero_count > k, shrink left until we've removed a zero. The window size at each step is a candidate answer.

**Algorithm**
1. Expand right pointer. If nums[right] == 0, increment zero_count.
2. While zero_count > k: if nums[left] == 0, decrement zero_count. Move left forward.
3. Update max_length = max(max_length, right - left + 1).

**Code**
```python
def longestOnes(self, nums, k):
    left = 0
    zero_count = 0
    max_len = 0
    for right in range(len(nums)):
        if nums[right] == 0:
            zero_count += 1
        while zero_count > k:
            if nums[left] == 0:
                zero_count -= 1
            left += 1
        max_len = max(max_len, right - left + 1)
    return max_len
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: always — optimal sliding window.

---

### Approach 2 — Sliding Window (Non-Shrinking)

**Intuition**
Instead of shrinking the window, just move left by 1 when zero_count > k. The window never shrinks, only grows or stays the same. The final window size is the answer.

**Code**
```python
def longestOnes(self, nums, k):
    left = 0
    zero_count = 0
    for right in range(len(nums)):
        if nums[right] == 0:
            zero_count += 1
        if zero_count > k:
            if nums[left] == 0:
                zero_count -= 1
            left += 1
    return len(nums) - left
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: slightly cleaner — no max tracking needed.
- Avoid when: harder to understand conceptually.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Sliding Window (while) | O(n) | O(1) | Clear, standard |
| Non-Shrinking Window | O(n) | O(1) | Elegant variant |

## Key Takeaway

"Flip at most k zeros" is equivalent to "find the longest window containing at most k zeros." This reframing turns a modification problem into a standard sliding window problem. The pattern generalizes: "longest subarray with at most k [bad elements]."

## Related Problems

- [Longest Substring Without Repeating Characters](../longest-substring-without-repeating-characters/) — #3
- [Longest Repeating Character Replacement](../longest-repeating-character-replacement/) — #424
- [Minimum Size Subarray Sum](../minimum-size-subarray-sum/) — #209
- [Maximum Average Subarray I](../maximum-average-subarray-i/) — #643
