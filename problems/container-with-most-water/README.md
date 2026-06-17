# 11. Container With Most Water

## Problem Statement

Given an integer array `height` of length `n`, where each element represents the height of a vertical line drawn at position `i`, find two lines that together with the x-axis form a container that holds the most water. Return the maximum amount of water the container can store.

The container cannot be tilted -- only the area formed by the two chosen lines and the horizontal distance between them counts.

**Constraints:**
- `n >= 2`
- `height[i] >= 0`

---

## Examples

### Example 1

```
Input: height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
Output: 49
```

**Trace (Two Pointers):**

```
Step  l  r  height[l]  height[r]  width  min_h  area  max_area  move
 1    0  8      1          7        8      1      8       8      l++ (1 < 7)
 2    1  8      8          7        7      7     49      49      r-- (8 >= 7)
 3    1  7      8          3        6      3     18      49      r-- (8 >= 3)
 4    1  6      8          8        5      8     40      49      r-- (8 >= 8)
 5    1  5      8          4        4      4     16      49      r-- (8 >= 4)
 6    1  4      8          5        3      5     15      49      r-- (8 >= 5)
 7    1  3      8          2        2      2      4      49      r-- (8 >= 2)
 8    1  2      8          6        1      6      6      49      r-- (8 >= 6)
     l >= r → stop
```

Result: **49** (lines at indices 1 and 8, heights 8 and 7, width 7).

### Example 2

```
Input: height = [1, 1]
Output: 1
```

**Trace (Two Pointers):**

```
Step  l  r  height[l]  height[r]  width  min_h  area  max_area  move
 1    0  1      1          1        1      1      1       1      r-- (1 >= 1)
     l >= r → stop
```

Result: **1**.

---

## Solutions

### Approach 1 -- Brute Force

**Intuition**

Try every possible pair of lines and compute the water each pair can hold. The answer is the maximum across all pairs. This is the most straightforward approach: simply enumerate all choices.

**Algorithm**

1. For each index `i` from `0` to `n - 2`:
   - For each index `j` from `i + 1` to `n - 1`:
     - Compute `area = (j - i) * min(height[i], height[j])`.
     - Update the running maximum.
2. Return the maximum area found.

**Code** -- see `solutions.py`, class `BruteForce`.

**Complexity**

| | Value | Justification |
|---|---|---|
| Time | O(n^2) | Two nested loops over all pairs; there are n*(n-1)/2 pairs. |
| Space | O(1) | Only a few integer variables are used. |

**When to use this approach**

- When `n` is very small (say, under a few hundred) and simplicity matters more than speed.
- As a correctness reference to validate a more optimized solution.

---

### Approach 2 -- Two Pointers

**Intuition**

Start with the widest container (left pointer at index 0, right pointer at index n-1). The only way to potentially find a larger area is to increase the height of the shorter side, because:

- **Width is decreasing** as the pointers move inward, so we need a taller minimum height to compensate.
- **Moving the taller side can never help.** The area is limited by `min(height[l], height[r])`. If we move the taller pointer inward, the width shrinks by 1 and the limiting height stays the same or gets worse -- the area cannot increase.
- **Moving the shorter side might help.** We lose 1 unit of width, but we might find a taller line that raises the minimum height enough to more than compensate.

This greedy reasoning guarantees that we never skip a pair that could be the global maximum, so one pass through the array is sufficient.

**Algorithm**

1. Place `l = 0` and `r = n - 1`.
2. While `l < r`:
   - Compute the area: `width = r - l`, `h = min(height[l], height[r])`, `area = width * h`.
   - Update `max_area`.
   - Move the pointer that points to the shorter line inward (if equal, either works).
3. Return `max_area`.

**Code** -- see `solutions.py`, class `TwoPointers`.

**Complexity**

| | Value | Justification |
|---|---|---|
| Time | O(n) | Each pointer moves at most n-1 times; total work is at most 2*(n-1) comparisons. |
| Space | O(1) | Only a few integer variables are used. |

**When to use this approach**

- The optimal choice for this problem in interviews and contests.
- Any time two boundary pointers can be narrowed greedily based on a monotonic argument (see Related Problems).

---

## Approach Comparison

| Approach | Time | Space | Strengths | Weaknesses |
|---|---|---|---|---|
| Brute Force | O(n^2) | O(1) | Simple, easy to verify | Too slow for large n |
| Two Pointers | O(n) | O(1) | Optimal time and space | Requires understanding the greedy proof |

---

## Key Takeaway

When a problem involves maximizing or minimizing a quantity defined by two endpoints of an array, consider the **two-pointer technique** starting from the extremes and narrowing inward. The critical insight is proving that moving the pointer at the *limiting* side is the only move that can improve the result -- this eliminates the need to check all pairs.

---

## Related Problems

- **42. Trapping Rain Water** -- also uses two pointers on heights, but accumulates water at every position.
- **15. 3Sum** -- two pointers after sorting to avoid O(n^3) brute force.
- **167. Two Sum II (sorted array)** -- classic two-pointer narrowing on a sorted array.
