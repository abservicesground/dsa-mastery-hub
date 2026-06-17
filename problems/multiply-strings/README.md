# Multiply Strings (LeetCode #43)

## Problem Statement

Given two non-negative integers represented as strings, return their product as a string. Do not use built-in BigInteger or convert inputs to integers directly.

**Constraints:**
- 1 ≤ num1.length, num2.length ≤ 200
- num1, num2 consist of digits only and have no leading zeros (except "0")

## Examples

**Example 1:**
```
Input: num1 = "123", num2 = "456"
Output: "56088"
```

## Solutions

### Approach 1 — Grade-School Multiplication

**Intuition**
Simulate long multiplication. Position i of num1 times position j of num2 contributes to positions i+j and i+j+1 in the result. Use an array to accumulate products, then handle carries.

**Code**
```python
def multiply(self, num1, num2):
    if num1 == "0" or num2 == "0": return "0"
    m, n = len(num1), len(num2)
    result = [0] * (m + n)
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            product = int(num1[i]) * int(num2[j])
            pos1, pos2 = i + j, i + j + 1
            total = product + result[pos2]
            result[pos2] = total % 10
            result[pos1] += total // 10
    # Remove leading zeros
    result_str = ''.join(map(str, result)).lstrip('0')
    return result_str or "0"
```

**Complexity**
- Time: O(m × n). Space: O(m + n).

**When to use this approach**
- Best when: always — standard simulation.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Grade-School | O(m·n) | O(m+n) | Only approach needed |

## Key Takeaway

The position formula `i + j` and `i + j + 1` maps digit-pair products to result positions, just like manual multiplication. The result array has at most m + n digits. Handling carries in-place during accumulation simplifies the logic.

## Related Problems

- [Add Binary](../add-binary/) — #67 — String arithmetic
- [Plus One](../plus-one/) — #66
