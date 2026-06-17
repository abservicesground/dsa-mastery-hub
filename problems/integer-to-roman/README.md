# Integer to Roman (LeetCode #12)

## Problem Statement

Convert an integer to a Roman numeral string. 1 ≤ num ≤ 3999.

## Solutions

### Approach 1 — Greedy with Value Table

**Code**
```python
def intToRoman(self, num):
    vals = [(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),
            (90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]
    result = []
    for v, s in vals:
        while num >= v:
            result.append(s)
            num -= v
    return ''.join(result)
```

**Complexity:** Time O(1) (bounded), Space O(1).

## Related Problems
- [Roman to Integer](../roman-to-integer/) — #13
