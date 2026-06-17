# Trapping Rain Water

**LeetCode #42** | Hard | Array, Two Pointers, Dynamic Programming

## Problem Statement

Given an array of non-negative integers `height` where each element represents the height of a bar with width 1, compute how much rainwater can be trapped between the bars after it rains.

**Constraints:**
- `n == height.length`
- `1 <= n <= 2 * 10^4`
- `0 <= height[i] <= 10^5`

---

## Examples

### Example 1

**Input:** `height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]`
**Output:** `6`

**Visual:**

```
         #
 #~~~~~~~#~#~~~#
 #~~~#~~~####~##
 #~#~##~######~#
[0,1,0,2,1,0,1,3,2,1,2,1]
```

(The `~` characters represent trapped water.)

**Trace:**
- At index 2 (height 0): max_left = 1, max_right = 3, water = min(1, 3) - 0 = 1.
- At index 4 (height 1): max_left = 2, max_right = 3, water = min(2, 3) - 1 = 1.
- At index 5 (height 0): max_left = 2, max_right = 3, water = min(2, 3) - 0 = 2.
- At index 6 (height 1): max_left = 2, max_right = 3, water = min(2, 3) - 1 = 1.
- At index 9 (height 1): max_left = 3, max_right = 2, water = min(3, 2) - 1 = 1.
- Total = 1 + 1 + 2 + 1 + 1 = 6.

### Example 2

**Input:** `height = [4, 2, 0, 3, 2, 5]`
**Output:** `9`

**Trace:**
- Index 1 (height 2): max_left = 4, max_right = 5, water = min(4, 5) - 2 = 2.
- Index 2 (height 0): max_left = 4, max_right = 5, water = min(4, 5) - 0 = 4.
- Index 3 (height 3): max_left = 4, max_right = 5, water = min(4, 5) - 3 = 1.
- Index 4 (height 2): max_left = 4, max_right = 5, water = min(4, 5) - 2 = 2.
- Total = 2 + 4 + 1 + 2 = 9.

### Example 3

**Input:** `height = [1, 0, 1]`
**Output:** `1`

**Trace:**
- Index 1 (height 0): max_left = 1, max_right = 1, water = min(1, 1) - 0 = 1.
- Total = 1.

---

## Solutions

### Approach 1 — Brute Force (Per-Index Scan)

**Intuition**

For each bar, the water it can trap equals `min(max_height_to_its_left, max_height_to_its_right) - its_own_height`, clamped to zero. The brute force approach simply scans left and right from each index to find those maxima. This is correct but redundant — it recomputes the same max values over and over.

**Algorithm**

1. For each index `i` from `0` to `n - 1`:
   - Scan left from `i` to find the maximum height in `height[0..i]`.
   - Scan right from `i` to find the maximum height in `height[i..n-1]`.
   - Water at `i` = `max(0, min(max_left, max_right) - height[i])`.
2. Sum up the water at each index.

**Code**

```python
class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        total_water = 0

        for i in range(n):
            max_left = max(height[:i + 1])     # max height from 0..i
            max_right = max(height[i:])         # max height from i..n-1
            total_water += min(max_left, max_right) - height[i]

        return total_water
```

**Complexity**

- **Time: O(n^2)** — For each of the n indices, scanning left and right takes O(n) each.
- **Space: O(1)** — Only a constant number of variables used (ignoring the slicing overhead).

**When to use this approach**

- **Best when:** You need a quick, easy-to-understand solution for small inputs or to verify correctness of optimized approaches.
- **Avoid when:** n is large. The quadratic time makes it far too slow for the upper constraint of 2 * 10^4.

---

### Approach 2 — Prefix Max Arrays

**Intuition**

The brute force recalculates the left and right maxima at every index. We can precompute them in two linear passes: one left-to-right pass to build `max_left[i]` (the tallest bar from the start up to index `i`), and one right-to-left pass to build `max_right[i]` (the tallest bar from index `i` to the end). Then the water at each index is simply `max(0, min(max_left[i], max_right[i]) - height[i])`.

This is the baseline approach from Gregory Hogg.

**Algorithm**

1. Build array `max_left` where `max_left[i] = max(height[0], ..., height[i])`.
2. Build array `max_right` where `max_right[i] = max(height[i], ..., height[n-1])`.
3. For each index `i`, water = `max(0, min(max_left[i], max_right[i]) - height[i])`.
4. Sum all water values.

**Code**

```python
class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        if n == 0:
            return 0

        # Precompute max height from the left up to each index
        max_left = [0] * n
        max_left[0] = height[0]
        for i in range(1, n):
            max_left[i] = max(max_left[i - 1], height[i])

        # Precompute max height from the right up to each index
        max_right = [0] * n
        max_right[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            max_right[i] = max(max_right[i + 1], height[i])

        # Calculate trapped water at each position
        total_water = 0
        for i in range(n):
            total_water += min(max_left[i], max_right[i]) - height[i]

        return total_water
```

**Complexity**

- **Time: O(n)** — Three separate linear passes through the array.
- **Space: O(n)** — Two auxiliary arrays of size n to store prefix maxima.

**When to use this approach**

- **Best when:** You want a clear, easy-to-implement O(n) solution. The logic maps directly to the problem's structure and is easy to debug.
- **Avoid when:** You need O(1) space. The two extra arrays are unnecessary if you use the two-pointer technique.

---

### Approach 3 — Two Pointers (Optimal)

**Intuition**

The prefix max approach uses two arrays that we read in a single left-to-right pass. The key observation is that we do not need both arrays in full — at any point, the water level at an index is determined by the *smaller* of the two maxima. If `max_left < max_right`, the water at the left pointer depends only on `max_left` (the right side is guaranteed to be at least as tall). Similarly, if `max_right <= max_left`, the water at the right pointer depends only on `max_right`.

We maintain two pointers and two running maxima, advancing whichever pointer has the smaller maximum. This eliminates both auxiliary arrays.

**Algorithm**

1. Set `left = 0`, `right = n - 1`, `max_left = 0`, `max_right = 0`, `total_water = 0`.
2. While `left < right`:
   - If `height[left] < height[right]`:
     - If `height[left] >= max_left`, update `max_left = height[left]`.
     - Otherwise, add `max_left - height[left]` to `total_water`.
     - Increment `left`.
   - Else:
     - If `height[right] >= max_right`, update `max_right = height[right]`.
     - Otherwise, add `max_right - height[right]` to `total_water`.
     - Decrement `right`.

**Code**

```python
class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        max_left, max_right = 0, 0
        total_water = 0

        while left < right:
            if height[left] < height[right]:
                # Left side is the bottleneck — right side is at least as tall
                if height[left] >= max_left:
                    max_left = height[left]       # new left boundary
                else:
                    total_water += max_left - height[left]  # water trapped here
                left += 1
            else:
                # Right side is the bottleneck — left side is at least as tall
                if height[right] >= max_right:
                    max_right = height[right]     # new right boundary
                else:
                    total_water += max_right - height[right]  # water trapped here
                right -= 1

        return total_water
```

**Complexity**

- **Time: O(n)** — Each pointer moves at most n times total; every element is visited exactly once.
- **Space: O(1)** — Only a fixed number of integer variables regardless of input size.

**When to use this approach**

- **Best when:** You want optimal time and space. This is the ideal interview solution and handles the maximum constraints with ease.
- **Avoid when:** Rarely a reason to avoid it, but the prefix array approach may be easier to explain and debug under time pressure.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Brute Force (Per-Index Scan) | O(n^2) | O(1) | Understanding the core formula, small inputs |
| Prefix Max Arrays | O(n) | O(n) | Clean implementation, easy to extend |
| Two Pointers | O(n) | O(1) | Optimal solution, interviews |

---

## Key Takeaway

The two-pointer solution for trapping rain water is a direct optimization of the prefix max array approach. Once you see that the water level at each position depends on `min(max_left, max_right)`, the next insight is that you only need the *smaller* of the two maxima to make progress — the larger one acts as a guarantee. By advancing the pointer on the smaller side, you always know the bottleneck, eliminating the need to store the full prefix arrays. This "advance the weaker side" pattern appears in many two-pointer problems (e.g., Container With Most Water) and is worth internalizing as a general technique.

---

## Related Problems

- **[11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/)** — Similar two-pointer technique, but maximizes area instead of summing trapped water.
- **[84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/)** — Uses a monotonic stack to find bounded regions, a related pattern.
- **[238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)** — Uses the same prefix/suffix precomputation pattern.
- **[407. Trapping Rain Water II](https://leetcode.com/problems/trapping-rain-water-ii/)** — The 2D version of this problem, solved with a priority queue (min-heap) BFS.
- **[755. Pour Water](https://leetcode.com/problems/pour-water/)** — Simulation variant of water flowing over terrain.
