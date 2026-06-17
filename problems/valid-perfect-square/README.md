# Valid Perfect Square (LeetCode #367)

## Problem Statement

Given a positive integer `num`, return `true` if it is a perfect square, `false` otherwise. You must not use any built-in square root function.

**Constraints:** 1 ≤ num ≤ 2³¹ - 1.

## Examples

**Example 1:** `num = 16` → `true` (4 × 4 = 16)

**Example 2:** `num = 14` → `false` (no integer squared equals 14)

## Solutions

### Approach 1 — Binary Search

**Intuition:** If num is a perfect square, its root lies in [1, num]. Binary search this range: compute mid², compare to num, and narrow accordingly.

**Algorithm:**
1. Set `left = 1`, `right = num`.
2. Compute `mid` and `mid * mid`.
3. If `mid * mid == num`, return true.
4. If `mid * mid < num`, search right half; otherwise search left half.
5. If loop ends without a match, return false.

**Code:**
```python
def isPerfectSquare(self, num):
    left, right = 1, num
    while left <= right:
        mid = (left + right) // 2
        square = mid * mid
        if square == num:
            return True
        elif square < num:
            left = mid + 1
        else:
            right = mid - 1
    return False
```

**Complexity:**
- Time: O(log n) — binary search over [1, n].
- Space: O(1).

**When to use this approach:**
- Best when: You need a clean, efficient O(log n) solution.
- Avoid when: You want a math-based approach with potentially fewer iterations for small inputs.

### Approach 2 — Newton's Method

**Intuition:** Newton's method for finding √n converges quadratically. Start with a guess and iteratively refine: `guess = (guess + num / guess) / 2`. When `guess² ≤ num`, check if it's exact.

**Algorithm:**
1. Start with `guess = num`.
2. While `guess * guess > num`, update `guess = (guess + num // guess) // 2`.
3. Return whether `guess * guess == num`.

**Code:**
```python
def isPerfectSquare(self, num):
    guess = num
    while guess * guess > num:
        guess = (guess + num // guess) // 2
    return guess * guess == num
```

**Complexity:**
- Time: O(log log n) — Newton's method has quadratic convergence.
- Space: O(1).

**When to use this approach:**
- Best when: You want the theoretically fastest convergence.
- Avoid when: The constant factor overhead matters more than asymptotic superiority (rare for this problem size).

## Approach Comparison Table

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Binary Search | O(log n) | O(1) | Clear, standard approach |
| Newton's Method | O(log log n) | O(1) | Fastest convergence, math-oriented |

## Key Takeaway

This problem demonstrates how binary search applies beyond arrays — it works whenever you have a monotonic function over a searchable range. The same "binary search on answer" pattern appears in problems like Koko Eating Bananas and Capacity to Ship Packages.

## Related Problems
- [Binary Search](../binary-search/) — #704
- [Search Insert Position](../search-insert-position/) — #35
- [Pow(x, n)](../pow-x-n/) — #50
- [Single Number](../single-number/) — #136
