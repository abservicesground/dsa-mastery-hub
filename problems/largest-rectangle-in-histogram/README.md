# Largest Rectangle in Histogram

**LeetCode #84** | Hard | Array, Stack, Monotonic Stack

## Problem Statement

Given an array of integers `heights` where `heights[i]` represents the height of a bar in a histogram (each bar has width 1), find the area of the largest rectangle that can be formed within the histogram. The rectangle must be aligned with the coordinate axes (i.e., its sides are horizontal and vertical).

**Constraints:**
- `1 <= heights.length <= 10^5`
- `0 <= heights[i] <= 10^4`

---

## Examples

### Example 1

**Input:** `heights = [2, 1, 5, 6, 2, 3]`
**Output:** `10`

**Explanation:** The largest rectangle spans indices 2 and 3 (heights 5 and 6). The limiting height is 5, so the area is 5 * 2 = 10.

**Trace (Monotonic Stack):**
- i=0, h=2 — stack empty, push (0, 2). Stack: `[(0, 2)]`
- i=1, h=1 — 1 < 2 (stack top height). Pop (0, 2), width = 1-0 = 1, area = 2*1 = 2, maxArea = 2. Start extends back to index 0. Push (0, 1). Stack: `[(0, 1)]`
- i=2, h=5 — 5 >= 1, push (2, 5). Stack: `[(0, 1), (2, 5)]`
- i=3, h=6 — 6 >= 5, push (3, 6). Stack: `[(0, 1), (2, 5), (3, 6)]`
- i=4, h=2 — 2 < 6. Pop (3, 6), width = 4-3 = 1, area = 6. 2 < 5. Pop (2, 5), width = 4-2 = 2, area = 10, maxArea = 10. Push (2, 2). Stack: `[(0, 1), (2, 2)]`
- i=5, h=3 — 3 >= 2, push (5, 3). Stack: `[(0, 1), (2, 2), (5, 3)]`
- Flush remaining: Pop (5, 3), width = 6-5 = 1, area = 3. Pop (2, 2), width = 6-2 = 4, area = 8. Pop (0, 1), width = 6-0 = 6, area = 6.
- Result: `10`

### Example 2

**Input:** `heights = [2, 4]`
**Output:** `4`

**Trace (Monotonic Stack):**
- i=0, h=2 — push (0, 2). Stack: `[(0, 2)]`
- i=1, h=4 — 4 >= 2, push (1, 4). Stack: `[(0, 2), (1, 4)]`
- Flush: Pop (1, 4), width = 2-1 = 1, area = 4. Pop (0, 2), width = 2-0 = 2, area = 4.
- Result: `4`

### Example 3

**Input:** `heights = [1, 1, 1, 1]`
**Output:** `4`

**Trace (Monotonic Stack):**
- All bars have the same height, so no pops happen during iteration.
- Flush: Pop from right to left. The first bar (index 0, height 1) spans the full width of 4. Area = 1 * 4 = 4.
- Result: `4`

---

## Solutions

### Approach 1 — Brute Force

**Intuition**

For every pair of bars, consider the rectangle formed by taking the minimum height between them (inclusive) and multiplying by the width. Track the maximum area seen.

**Algorithm**

1. Initialize `max_area = 0`.
2. For each index `i` from `0` to `n-1`:
   - Track `min_height = heights[i]`.
   - For each index `j` from `i` to `n-1`:
     - Update `min_height = min(min_height, heights[j])`.
     - Compute `area = min_height * (j - i + 1)`.
     - Update `max_area` if `area` is larger.
3. Return `max_area`.

**Code**

```python
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        n = len(heights)
        max_area = 0
        for i in range(n):
            min_height = heights[i]
            for j in range(i, n):
                min_height = min(min_height, heights[j])
                area = min_height * (j - i + 1)
                max_area = max(max_area, area)
        return max_area
```

**Complexity**

- **Time: O(n^2)** — Two nested loops each iterating up to n times. Every subarray's minimum height is computed on the fly.
- **Space: O(1)** — Only a few tracking variables are used.

**When to use this approach**

- **Best when:** The input is very small, or you need a straightforward solution to verify correctness.
- **Avoid when:** The input can reach 10^5 elements. The quadratic time will cause time-limit-exceeded errors.

---

### Approach 2 — Monotonic Increasing Stack

**Intuition**

We maintain a stack of bars in increasing order of height. When we encounter a bar shorter than the stack's top, we know the top bar can no longer extend to the right — we have found its right boundary. The left boundary is the element below it on the stack (or the start of the array). By tracking the starting index of each bar's extendable range, we compute areas as bars are popped.

The key insight is that each bar is pushed and popped at most once, so the total work is O(n). The stack holds pairs of `(start_index, height)` where `start_index` is the leftmost position the bar's height can still extend to.

**Algorithm**

1. Initialize `max_area = 0` and an empty stack of `(start_index, height)` pairs.
2. For each index `i` from `0` to `n-1`:
   - Set `start = i`.
   - While the stack is not empty AND `heights[i] < stack[-1][1]`:
     - Pop `(popped_start, popped_height)`.
     - Compute `area = popped_height * (i - popped_start)`.
     - Update `max_area` if `area` is larger.
     - Set `start = popped_start` (current bar inherits the popped bar's left boundary).
   - Push `(start, heights[i])` onto the stack.
3. After the loop, flush the remaining stack entries. For each `(start, height)`:
   - Compute `area = height * (n - start)`.
   - Update `max_area` if `area` is larger.
4. Return `max_area`.

**Code**

```python
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        max_area = 0
        stack = []  # monotonic increasing stack of (start_index, height)
        n = len(heights)

        for i, h in enumerate(heights):
            start = i
            # Pop taller bars — they cannot extend past the current bar
            while stack and stack[-1][1] > h:
                popped_start, popped_height = stack.pop()
                area = popped_height * (i - popped_start)
                max_area = max(max_area, area)
                start = popped_start  # current bar extends back to where the popped bar started

            stack.append((start, h))

        # Flush remaining bars — they extend all the way to the end of the array
        for start, height in stack:
            area = height * (n - start)
            max_area = max(max_area, area)

        return max_area
```

**Complexity**

- **Time: O(n)** — Each bar is pushed once and popped at most once. The total number of push and pop operations is at most 2n.
- **Space: O(n)** — The stack can hold up to n entries when the input is strictly increasing.

**When to use this approach**

- **Best when:** The input can be large (up to 10^5 elements). This is the optimal solution and the expected approach in interviews.
- **Avoid when:** There is no real reason to avoid this approach. It is strictly better than brute force.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Brute Force | O(n^2) | O(1) | Small inputs, correctness verification |
| Monotonic Increasing Stack | O(n) | O(n) | Large inputs, interviews, production code |

---

## Key Takeaway

The Largest Rectangle in Histogram is the definitive problem for the **monotonic increasing stack** pattern. The core technique is: maintain a stack of bars in increasing height order, and when a shorter bar arrives, pop taller bars to compute their maximum rectangular area. By tracking the leftmost index each bar can extend to, we efficiently determine both the left and right boundaries of every possible rectangle. This pattern of **using a monotonic stack to determine how far each element can extend** generalizes to many problems — Trapping Rain Water, Maximal Rectangle in a binary matrix, and any scenario where you need to find the nearest smaller element on both sides.

---

## Related Problems

- **[42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)** — Uses a monotonic stack (or two-pointer) to find bounded regions between bars.
- **[85. Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/)** — Builds a histogram for each row of a binary matrix and applies this exact algorithm per row.
- **[739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/)** — Monotonic decreasing stack to find the next greater element for each position.
- **[496. Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/)** — Classic next-greater-element problem using a monotonic stack.
- **[901. Online Stock Span](https://leetcode.com/problems/online-stock-span/)** — Monotonic stack applied to find consecutive days with smaller or equal prices.
