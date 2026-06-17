# Number of 1 Bits

**LeetCode #191** | Easy | Bit Manipulation

## Problem Statement

Given an unsigned 32-bit integer `n`, return the number of `1` bits in its binary representation (also known as the **Hamming weight**).

**Constraints:**
- The input is an unsigned 32-bit integer (i.e., `0 <= n <= 2^31 - 1` in Python's signed representation).

---

## Examples

### Example 1

**Input:** `n = 11`
**Output:** `3`

**Trace:**
- Binary representation of 11: `1011`
- Bits that are `1`: positions 0, 1, and 3
  - `1 0 1 1`
  -  ^   ^ ^  → three 1-bits
- Total: 3.

### Example 2

**Input:** `n = 128`
**Output:** `1`

**Trace:**
- Binary representation of 128: `10000000`
- Only bit 7 is set:
  - `1 0 0 0 0 0 0 0`
  -  ^                → one 1-bit
- Total: 1.

### Example 3

**Input:** `n = 2147483645`
**Output:** `30`

**Trace:**
- Binary: `01111111111111111111111111111101` (32 bits)
- All bits are `1` except bit 0 and bit 31 → 30 set bits.
- Total: 30.

---

## Solutions

### Approach 1 — Bit Shift and Check Each Bit

**Intuition**

A 32-bit integer has exactly 32 bits. We can examine each bit one at a time by checking whether the least-significant bit is `1` (using `n & 1`), then right-shifting `n` to bring the next bit into position. After 32 iterations we have counted every set bit.

**Algorithm**

1. Initialize a counter to 0.
2. Loop 32 times:
   - If `n & 1 == 1`, increment the counter.
   - Right-shift `n` by 1.
3. Return the counter.

**Code**

```python
class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        for _ in range(32):
            count += n & 1
            n >>= 1
        return count
```

**Complexity**

- **Time: O(32) = O(1)** — Always exactly 32 iterations regardless of the input value.
- **Space: O(1)** — Only a counter variable is used.

**When to use this approach**

- **Best when:** You want a straightforward, easy-to-explain solution that inspects every bit position.
- **Avoid when:** You want to skip over zero bits and finish faster for sparse inputs (few 1-bits).

---

### Approach 2 — Brian Kernighan's Bit Trick

**Intuition**

The expression `n & (n - 1)` clears the **lowest set bit** of `n`. For example, if `n = 12` (`1100`), then `n - 1 = 11` (`1011`), and `n & (n - 1) = 8` (`1000`) — the lowest `1` at position 2 has been removed. By repeating this operation until `n` becomes 0, we iterate exactly as many times as there are set bits — no wasted iterations on zero bits.

**Algorithm**

1. Initialize a counter to 0.
2. While `n != 0`:
   - Set `n = n & (n - 1)` (clear the lowest set bit).
   - Increment the counter.
3. Return the counter.

**Code**

```python
class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        while n:
            n = n & (n - 1)
            count += 1
        return count
```

**Complexity**

- **Time: O(k)** where `k` is the number of set bits — Each iteration removes exactly one `1` bit, so the loop runs `k` times (at most 32).
- **Space: O(1)** — Only a counter variable is used.

**When to use this approach**

- **Best when:** You want the optimal bit-manipulation solution for interviews. This is the classic trick interviewers look for with this problem.
- **Avoid when:** Readability is the top priority and your audience is unfamiliar with bit tricks.

---

### Approach 3 — Built-in Count

**Intuition**

Python's `bin()` function converts an integer to its binary string representation (e.g., `bin(11)` returns `'0b1011'`). Calling `.count('1')` on that string counts the set bits directly. This is the most concise solution and leverages optimized built-in functions.

**Algorithm**

1. Convert `n` to a binary string with `bin(n)`.
2. Count occurrences of the character `'1'` in the string.
3. Return the count.

**Code**

```python
class Solution:
    def hammingWeight(self, n: int) -> int:
        return bin(n).count('1')
```

**Complexity**

- **Time: O(32) = O(1)** — `bin()` produces at most 32 binary digits, and `.count('1')` scans the string once.
- **Space: O(32) = O(1)** — The binary string is at most 34 characters (including the `'0b'` prefix).

**When to use this approach**

- **Best when:** You want a quick one-liner in Python, or this is a helper step inside a larger problem.
- **Avoid when:** The interviewer expects you to demonstrate bit-manipulation skills — this sidesteps the core concept.

---

## Approach Comparison

| Approach | Time | Space | Iterations | Best For |
|---|---|---|---|---|
| Bit Shift and Check | O(32) | O(1) | Always 32 | Clear, brute-force baseline |
| Brian Kernighan's Trick | O(k) | O(1) | Only k (set bits) | Optimal interview answer |
| Built-in Count | O(32) | O(1) | N/A (built-in) | Quick Pythonic one-liner |

---

## Key Takeaway

The `n & (n - 1)` trick is one of the most important bit-manipulation primitives. It clears the lowest set bit in a single operation, which lets you count set bits in O(k) time where k is the number of 1-bits — skipping all the zeros entirely. This same trick appears in many other problems: checking if a number is a power of two (`n & (n - 1) == 0`), finding the lowest set bit, and toggling specific bits. Mastering this single operation unlocks a wide family of bit-manipulation problems.

---

## Related Problems

- **[338. Counting Bits](https://leetcode.com/problems/counting-bits/)** — Count set bits for every number from 0 to `n`; uses the same `n & (n - 1)` trick with DP.
- **[231. Power of Two](https://leetcode.com/problems/power-of-two/)** — A number is a power of two if and only if `n & (n - 1) == 0` (exactly one set bit).
- **[190. Reverse Bits](https://leetcode.com/problems/reverse-bits/)** — Reverse the bit order of a 32-bit integer; a companion problem to Number of 1 Bits.
- **[461. Hamming Distance](https://leetcode.com/problems/hamming-distance/)** — XOR two numbers and count the set bits in the result — directly reduces to this problem.
- **[201. Bitwise AND of Numbers Range](https://leetcode.com/problems/bitwise-and-of-numbers-range/)** — Uses repeated `n & (n - 1)` to find the common prefix of a range.
