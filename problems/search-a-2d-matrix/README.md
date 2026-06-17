# Search a 2D Matrix (LeetCode #74)

## Problem Statement

Given an m×n matrix where each row is sorted and the first element of each row is greater than the last element of the previous row, determine if a target value exists in the matrix.

**Constraints:**
- m == matrix.length, n == matrix[i].length
- 1 ≤ m, n ≤ 100
- -10⁴ ≤ matrix[i][j], target ≤ 10⁴

## Examples

**Example 1:**
```
Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3
Output: true
```

## Solutions

### Approach 1 — Single Binary Search

**Intuition**
Treat the 2D matrix as a flat sorted array. Index k maps to row k//n, col k%n. Standard binary search on indices 0 to m*n-1.

**Code**
```python
def searchMatrix(self, matrix, target):
    m, n = len(matrix), len(matrix[0])
    lo, hi = 0, m * n - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        val = matrix[mid // n][mid % n]
        if val == target: return True
        elif val < target: lo = mid + 1
        else: hi = mid - 1
    return False
```

**Complexity**
- Time: O(log(m·n)). Space: O(1).

**When to use this approach**
- Best when: always — elegant single binary search.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Single Binary Search | O(log(m·n)) | O(1) | Only approach needed |

## Key Takeaway

A matrix with sorted rows where each row starts after the previous row ends is effectively a flat sorted array. The index mapping `row = mid // cols, col = mid % cols` converts between 1D and 2D coordinates.

## Related Problems

- [Binary Search](../binary-search/) — #704
- [Search in Rotated Sorted Array](../search-in-rotated-sorted-array/) — #33
- [Koko Eating Bananas](../koko-eating-bananas/) — #875
