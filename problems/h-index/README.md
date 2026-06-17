# H-Index (LeetCode #274)

## Problem Statement

Given an array of integers `citations` where citations[i] is the number of citations a researcher received for their i-th paper, return the researcher's h-index. The h-index is the maximum value h such that the researcher has at least h papers with at least h citations each.

**Constraints:**
- n == citations.length
- 1 ≤ n ≤ 5000
- 0 ≤ citations[i] ≤ 1000

## Examples

**Example 1:**
```
Input: citations = [3,0,6,1,5]
Output: 3
3 papers have ≥ 3 citations (papers with 3, 6, 5 citations).
```

**Example 2:**
```
Input: citations = [1,3,1]
Output: 1
```

## Solutions

### Approach 1 — Counting Sort

**Intuition**
Create a count array where count[i] = number of papers with exactly i citations (papers with ≥ n citations go into count[n]). Then scan from high to low, accumulating papers, and return the first h where accumulated papers ≥ h.

**Code**
```python
def hIndex(self, citations):
    n = len(citations)
    count = [0] * (n + 1)
    for c in citations:
        count[min(c, n)] += 1
    total = 0
    for h in range(n, -1, -1):
        total += count[h]
        if total >= h:
            return h
    return 0
```

**Complexity**
- Time: O(n). Space: O(n).

**When to use this approach**
- Best when: optimal O(n) solution.

---

### Approach 2 — Sort and Scan

**Intuition**
Sort citations in descending order. The h-index is the largest h such that citations[h-1] ≥ h.

**Code**
```python
def hIndex(self, citations):
    citations.sort(reverse=True)
    h = 0
    for i, c in enumerate(citations):
        if c >= i + 1:
            h = i + 1
        else:
            break
    return h
```

**Complexity**
- Time: O(n log n). Space: O(1).

**When to use this approach**
- Best when: simpler to understand; sort is acceptable.
- Avoid when: O(n) is needed.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Counting Sort | O(n) | O(n) | Optimal |
| Sort and Scan | O(n log n) | O(1) | Simpler logic |

## Key Takeaway

Counting sort shines when the value range is bounded. Since h-index ≤ n, we only need n+1 buckets. Scanning from high to low and accumulating counts is a pattern that appears in bucket sort, radix sort, and top-k problems.

## Related Problems

- [Top K Frequent Elements](../top-k-frequent-elements/) — #347 — Bucket sort
- [Kth Largest Element](../kth-largest-element-in-an-array/) — #215
- [Sort Colors](https://leetcode.com/problems/sort-colors/) — #75 — Counting sort variant
