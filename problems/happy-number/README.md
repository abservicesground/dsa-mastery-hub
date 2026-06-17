# Happy Number (LeetCode #202)

## Problem Statement

A happy number is defined by repeatedly replacing a number with the sum of the squares of its digits until it reaches 1 (happy) or loops endlessly (not happy). Return true if n is a happy number.

**Constraints:**
- 1 ≤ n ≤ 2³¹ - 1

## Examples

**Example 1:**
```
Input: n = 19
Output: true
19 → 1²+9² = 82 → 8²+2² = 68 → 6²+8² = 100 → 1²+0²+0² = 1
```

**Example 2:**
```
Input: n = 2
Output: false (enters a cycle)
```

## Solutions

### Approach 1 — Hash Set (Cycle Detection)

**Intuition**
Track all seen numbers. If we see a repeat, there's a cycle and the number isn't happy.

**Code**
```python
def isHappy(self, n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1
```

**Complexity**
- Time: O(log n) per step, O(k) steps. Space: O(k) for seen set.

**When to use this approach**
- Best when: clear and simple.

---

### Approach 2 — Floyd's Cycle Detection

**Intuition**
Treat the sequence as a linked list. Use slow/fast pointers to detect cycles without extra space.

**Code**
```python
def isHappy(self, n):
    def next_num(num):
        return sum(int(d) ** 2 for d in str(num))
    slow = n
    fast = next_num(n)
    while fast != 1 and slow != fast:
        slow = next_num(slow)
        fast = next_num(next_num(fast))
    return fast == 1
```

**Complexity**
- Time: O(log n) per step. Space: O(1).

**When to use this approach**
- Best when: O(1) space required.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Hash Set | O(k log n) | O(k) | Simple |
| Floyd's | O(k log n) | O(1) | Space-efficient |

## Key Takeaway

This problem is cycle detection in disguise. Any sequence that either terminates or cycles can be analyzed with Floyd's tortoise-and-hare algorithm. The digit-sum-of-squares operation is just the "next pointer."

## Related Problems

- [Linked List Cycle](../linked-list-cycle/) — #141 — Floyd's algorithm
- [Add Binary](../add-binary/) — #67 — Digit manipulation
