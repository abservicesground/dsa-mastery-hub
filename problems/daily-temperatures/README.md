# Daily Temperatures

**LeetCode #739** | Medium | Array, Stack, Monotonic Stack

## Problem Statement

Given an array of integers `temperatures` representing daily temperatures, return an array `answer` where `answer[i]` is the number of days you have to wait after the `i`-th day to get a warmer temperature. If there is no future day with a warmer temperature, set `answer[i] = 0`.

**Constraints:**
- `1 <= temperatures.length <= 10^5`
- `30 <= temperatures[i] <= 100`

---

## Examples

### Example 1

**Input:** `temperatures = [73, 74, 75, 71, 69, 72, 76, 73]`
**Output:** `[1, 1, 4, 2, 1, 1, 0, 0]`

**Trace (Monotonic Stack):**
- i=0, temp=73 — stack empty, push index 0. Stack: `[0]`
- i=1, temp=74 — 74 > 73 (stack top). Pop 0, answer[0] = 1-0 = 1. Push 1. Stack: `[1]`
- i=2, temp=75 — 75 > 74 (stack top). Pop 1, answer[1] = 2-1 = 1. Push 2. Stack: `[2]`
- i=3, temp=71 — 71 < 75 (stack top). Push 3. Stack: `[2, 3]`
- i=4, temp=69 — 69 < 71 (stack top). Push 4. Stack: `[2, 3, 4]`
- i=5, temp=72 — 72 > 69 (stack top). Pop 4, answer[4] = 5-4 = 1. 72 > 71 (stack top). Pop 3, answer[3] = 5-3 = 2. 72 < 75 (stack top). Push 5. Stack: `[2, 5]`
- i=6, temp=76 — 76 > 72 (stack top). Pop 5, answer[5] = 6-5 = 1. 76 > 75 (stack top). Pop 2, answer[2] = 6-2 = 4. Push 6. Stack: `[6]`
- i=7, temp=73 — 73 < 76 (stack top). Push 7. Stack: `[6, 7]`
- Remaining indices 6 and 7 stay 0 (no warmer day found).
- Result: `[1, 1, 4, 2, 1, 1, 0, 0]`

### Example 2

**Input:** `temperatures = [30, 40, 50, 60]`
**Output:** `[1, 1, 1, 0]`

**Trace (Monotonic Stack):**
- i=0, temp=30 — stack empty, push 0. Stack: `[0]`
- i=1, temp=40 — 40 > 30. Pop 0, answer[0] = 1. Push 1. Stack: `[1]`
- i=2, temp=50 — 50 > 40. Pop 1, answer[1] = 1. Push 2. Stack: `[2]`
- i=3, temp=60 — 60 > 50. Pop 2, answer[2] = 1. Push 3. Stack: `[3]`
- Index 3 stays 0. Result: `[1, 1, 1, 0]`

### Example 3

**Input:** `temperatures = [30, 30, 30]`
**Output:** `[0, 0, 0]`

**Trace (Monotonic Stack):**
- i=0, temp=30 — stack empty, push 0. Stack: `[0]`
- i=1, temp=30 — 30 is NOT greater than 30. Push 1. Stack: `[0, 1]`
- i=2, temp=30 — 30 is NOT greater than 30. Push 2. Stack: `[0, 1, 2]`
- No indices are ever popped. All answers remain 0. Result: `[0, 0, 0]`

---

## Solutions

### Approach 1 — Brute Force

**Intuition**

The most direct approach: for each day, scan forward through every subsequent day to find the first one with a strictly higher temperature. The difference in indices gives the number of days to wait.

**Algorithm**

1. Initialize a result array of length `n` filled with zeros.
2. For each index `i` from `0` to `n-1`:
   - For each index `j` from `i+1` to `n-1`:
     - If `temperatures[j] > temperatures[i]`, set `answer[i] = j - i` and break out of the inner loop.
3. Return the result array.

**Code**

```python
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        answer = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                if temperatures[j] > temperatures[i]:
                    answer[i] = j - i
                    break
        return answer
```

**Complexity**

- **Time: O(n^2)** — For each of the n days, we may scan up to n-1 remaining days. In the worst case (e.g., strictly decreasing temperatures), every element scans to the end of the array.
- **Space: O(1)** — Beyond the output array, no additional data structures are used. (The output array itself is O(n) but is required by the problem.)

**When to use this approach**

- **Best when:** The input is very small, or you need a quick-and-dirty solution to verify correctness before optimizing.
- **Avoid when:** The input can reach 10^5 elements. The quadratic time complexity will cause time-limit-exceeded errors on large inputs.

---

### Approach 2 — Monotonic Decreasing Stack

**Intuition**

Instead of scanning forward from each day, we can process the array left to right and maintain a stack of indices whose temperatures have not yet found a warmer day. The stack naturally stays in monotonically decreasing order of temperature: if a new day's temperature is warmer than the top of the stack, we have found the answer for that top element.

The key insight is that when we encounter a temperature that is greater than the stack's top, we can resolve all stack entries that are smaller in a single pass — each element is pushed and popped at most once, giving O(n) total work.

**Algorithm**

1. Initialize a result array of length `n` filled with zeros.
2. Initialize an empty stack (it will hold indices).
3. For each index `i` from `0` to `n-1`:
   - While the stack is not empty AND `temperatures[i] > temperatures[stack[-1]]`:
     - Pop the top index `prev_idx` from the stack.
     - Set `answer[prev_idx] = i - prev_idx`.
   - Push `i` onto the stack.
4. Return the result array. (Any indices remaining on the stack never found a warmer day, so their answers stay 0.)

**Code**

```python
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        answer = [0] * n
        stack = []  # monotonic decreasing stack of indices

        for i in range(n):
            # Pop all indices whose temperature is less than the current day
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev_idx = stack.pop()
                answer[prev_idx] = i - prev_idx
            stack.append(i)

        return answer
```

**Complexity**

- **Time: O(n)** — Each index is pushed onto the stack exactly once and popped at most once. The total number of push and pop operations across the entire loop is at most 2n, making the overall work linear.
- **Space: O(n)** — In the worst case (strictly decreasing temperatures), every index is pushed onto the stack before any pops occur.

**When to use this approach**

- **Best when:** The input can be large (up to 10^5 elements). This is the optimal solution and the expected approach in interviews.
- **Avoid when:** There is no real reason to avoid this approach. It is strictly better than brute force in both theory and practice.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Brute Force | O(n^2) | O(1) | Small inputs, correctness verification |
| Monotonic Decreasing Stack | O(n) | O(n) | Large inputs, interviews, production code |

---

## Key Takeaway

Daily Temperatures is the classic introduction to the **monotonic stack** pattern. The core idea is: when you need to find the **next greater element** for each position in an array, a stack that maintains a decreasing order of values lets you resolve answers in O(n) total time. Each element enters the stack once and leaves once, so the amortized cost per element is O(1). This same pattern applies directly to a family of problems — Next Greater Element I/II, Stock Span, Largest Rectangle in Histogram — making it one of the most reusable algorithmic techniques in competitive programming and interviews.

---

## Related Problems

- **[496. Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/)** — Uses the same monotonic stack technique on a subset of elements from a circular-free array.
- **[503. Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/)** — Extends the pattern to a circular array by iterating through the array twice.
- **[901. Online Stock Span](https://leetcode.com/problems/online-stock-span/)** — Monotonic stack applied to find how many consecutive days the price was less than or equal to today's price.
- **[84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/)** — Uses a monotonic increasing stack to find boundaries of rectangles.
- **[42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)** — Can be solved with a monotonic stack to find bounded regions between bars.
