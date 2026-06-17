# Pow(x, n) (LeetCode #50)

## Problem Statement

Implement pow(x, n), which calculates x raised to the power n.

**Constraints:**
- -100.0 < x < 100.0
- -2³¹ ≤ n ≤ 2³¹ - 1
- n is an integer
- x is not zero when n is negative

## Examples

**Example 1:**
```
Input: x = 2.0, n = 10
Output: 1024.0
```

**Example 2:**
```
Input: x = 2.0, n = -2
Output: 0.25 (= 1/4)
```

## Solutions

### Approach 1 — Binary Exponentiation (Iterative)

**Intuition**
Use the binary representation of n. If the current bit is set, multiply result by x. Square x each iteration. Handle negative n by inverting x.

**Code**
```python
def myPow(self, x, n):
    if n < 0:
        x = 1 / x
        n = -n
    result = 1
    while n:
        if n & 1:
            result *= x
        x *= x
        n >>= 1
    return result
```

**Complexity**
- Time: O(log n). Space: O(1).

**When to use this approach**
- Best when: always — O(log n) with constant space.

---

### Approach 2 — Recursive

**Code**
```python
def myPow(self, x, n):
    if n == 0: return 1
    if n < 0: return self.myPow(1/x, -n)
    if n % 2 == 1: return x * self.myPow(x, n - 1)
    return self.myPow(x * x, n // 2)
```

**Complexity**
- Time: O(log n). Space: O(log n) stack.

**When to use this approach**
- Best when: cleaner recursive thinking.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Iterative | O(log n) | O(1) | Optimal |
| Recursive | O(log n) | O(log n) | Clean |

## Key Takeaway

Binary exponentiation (fast power) reduces O(n) multiplications to O(log n) by squaring at each step. This is fundamental in competitive programming, cryptography (modular exponentiation), and matrix exponentiation for recurrences.

## Related Problems

- [Climbing Stairs](../climbing-stairs/) — #70 — Can use matrix exponentiation
- [Fibonacci Number](../fibonacci-number/) — #509
