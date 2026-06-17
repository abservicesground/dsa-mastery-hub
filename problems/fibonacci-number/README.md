# Fibonacci Number (LeetCode #509)

## Problem Statement

The Fibonacci numbers form a sequence where each number is the sum of the two preceding ones: F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2). Given n, calculate F(n).

**Constraints:**
- 0 ≤ n ≤ 30

## Examples

**Example 1:**
```
Input: n = 2
Output: 1
F(2) = F(1) + F(0) = 1 + 0 = 1
```

**Example 2:**
```
Input: n = 4
Output: 3
F(4) = F(3) + F(2) = 2 + 1 = 3
```

## Solutions

### Approach 1 — Iterative (Space Optimized)

**Intuition**
Only the last two values are needed. Iterate from 2 to n, updating two variables.

**Code**
```python
def fib(self, n):
    if n <= 1: return n
    prev2, prev1 = 0, 1
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev2 + prev1
    return prev1
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: always — simplest and optimal for this constraint range.

---

### Approach 2 — Top-Down DP (Memoization)

**Intuition**
Recursive definition with caching. Demonstrates the memoization pattern.

**Code**
```python
def fib(self, n):
    from functools import lru_cache
    @lru_cache(maxsize=None)
    def dp(i):
        if i <= 1: return i
        return dp(i-1) + dp(i-2)
    return dp(n)
```

**Complexity**
- Time: O(n). Space: O(n).

**When to use this approach**
- Best when: teaching memoization as a concept.
- Avoid when: iterative is simpler for production.

---

### Approach 3 — Matrix Exponentiation

**Intuition**
`[[F(n+1), F(n)], [F(n), F(n-1)]] = [[1,1],[1,0]]^n`. Use fast exponentiation for O(log n) time.

**Code**
```python
def fib(self, n):
    if n <= 1: return n
    def multiply(A, B):
        return [
            [A[0][0]*B[0][0]+A[0][1]*B[1][0], A[0][0]*B[0][1]+A[0][1]*B[1][1]],
            [A[1][0]*B[0][0]+A[1][1]*B[1][0], A[1][0]*B[0][1]+A[1][1]*B[1][1]]
        ]
    def power(M, p):
        result = [[1,0],[0,1]]  # Identity
        while p:
            if p % 2: result = multiply(result, M)
            M = multiply(M, M)
            p //= 2
        return result
    return power([[1,1],[1,0]], n)[0][1]
```

**Complexity**
- Time: O(log n). Space: O(1).

**When to use this approach**
- Best when: n is extremely large (not needed for n ≤ 30 but good to know).
- Avoid when: n is small — iterative is simpler and fast enough.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Iterative | O(n) | O(1) | Default choice |
| Memoization | O(n) | O(n) | Teaching DP |
| Matrix Exponentiation | O(log n) | O(1) | Very large n |

## Key Takeaway

Fibonacci is the "hello world" of dynamic programming. It demonstrates all three DP implementation strategies: naive recursion (O(2^n)), memoization (O(n)), and bottom-up iteration with space optimization (O(n) time, O(1) space). The space optimization pattern — keeping only the last K values — applies to any DP with a fixed-width recurrence.

## Related Problems

- [Climbing Stairs](../climbing-stairs/) — #70 — Same recurrence
- [Min Cost Climbing Stairs](../min-cost-climbing-stairs/) — #746
- [House Robber](../house-robber/) — #198
- [Tribonacci Number](https://leetcode.com/problems/n-th-tribonacci-number/) — #1137
