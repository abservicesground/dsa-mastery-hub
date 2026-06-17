# Koko Eating Bananas

**LeetCode #875** | Medium | Array, Binary Search

## Problem Statement

Koko loves eating bananas. There are `n` piles of bananas, where `piles[i]` is the number of bananas in the `i`-th pile. The guards have gone and will return in `h` hours.

Koko can choose an eating speed `k` (bananas per hour). Each hour, she picks a pile and eats `k` bananas from it. If the pile has fewer than `k` bananas, she finishes the pile and does not eat more that hour (she cannot start another pile in the same hour).

Find the **minimum** integer eating speed `k` such that Koko can eat all bananas within `h` hours.

**Constraints:**
- `1 <= piles.length <= 10^4`
- `1 <= piles[i] <= 10^9`
- `piles.length <= h <= 10^9`

---

## Examples

### Example 1

**Input:** `piles = [3, 6, 7, 11], h = 8`
**Output:** `4`

**Trace:**
- At speed `k = 4`:
  - Pile 3: ceil(3/4) = 1 hour
  - Pile 6: ceil(6/4) = 2 hours
  - Pile 7: ceil(7/4) = 2 hours
  - Pile 11: ceil(11/4) = 3 hours
  - Total: 1 + 2 + 2 + 3 = 8 hours = h. Fits exactly.
- At speed `k = 3`: total = 1 + 2 + 3 + 4 = 10 > 8. Too slow.
- So the minimum speed is 4.

### Example 2

**Input:** `piles = [30, 11, 23, 4, 20], h = 5`
**Output:** `30`

**Trace:**
- There are 5 piles and exactly 5 hours, so Koko must finish each pile in 1 hour.
- The largest pile has 30 bananas, so `k = 30` is required. Any smaller `k` would take more than 1 hour on the pile of 30.

### Example 3

**Input:** `piles = [30, 11, 23, 4, 20], h = 6`
**Output:** `23`

**Trace:**
- At speed `k = 23`:
  - ceil(30/23) = 2, ceil(11/23) = 1, ceil(23/23) = 1, ceil(4/23) = 1, ceil(20/23) = 1
  - Total: 2 + 1 + 1 + 1 + 1 = 6 = h. Fits exactly.
- At speed `k = 22`: ceil(30/22) = 2, ceil(23/22) = 2, rest unchanged = 3. Total = 7 > 6. Too slow.

---

## Solutions

### Approach 1 — Brute Force (Linear Search)

**Intuition**

The minimum possible speed is 1 and the maximum useful speed is `max(piles)` (eating faster than the biggest pile has no benefit — you still spend 1 hour on each pile). We can try every speed from 1 upward and return the first one that works.

**Algorithm**

1. For each candidate speed `k` from 1 to `max(piles)`:
2. Compute total hours: for each pile `p`, add `ceil(p / k)`.
3. If total hours <= `h`, return `k`.

**Code**

```python
from math import ceil

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        for k in range(1, max(piles) + 1):
            total_hours = sum(ceil(p / k) for p in piles)
            if total_hours <= h:
                return k
```

**Complexity**

- **Time: O(n * max(piles))** — For each of up to `max(piles)` candidate speeds, we scan all `n` piles. With `max(piles)` up to 10^9, this is far too slow.
- **Space: O(1)** — Only a few variables used.

**When to use this approach**

- **Best when:** You want to verify correctness for small inputs or as a brute-force reference during testing.
- **Avoid when:** The input is large. With `max(piles)` up to 10^9, this approach will time out.

---

### Approach 2 — Binary Search on the Answer

**Intuition**

The key observation is that the feasibility function is **monotonic**: if speed `k` works (total hours <= `h`), then every speed greater than `k` also works. If speed `k` is too slow, every speed less than `k` is also too slow. This monotonic property means we can binary search over the answer space `[1, max(piles)]`.

At each step we test the middle speed. If it works, we search the lower half (looking for something smaller). If it fails, we search the upper half. This reduces the search from O(max(piles)) to O(log(max(piles))) candidates.

**Algorithm**

1. Set `left = 1`, `right = max(piles)`.
2. While `left < right`:
   - Compute `mid = (left + right) // 2`.
   - Calculate total hours at speed `mid`: `sum(ceil(p / mid) for p in piles)`.
   - If total hours <= `h`, set `right = mid` (this speed works; try slower).
   - Else set `left = mid + 1` (too slow; must go faster).
3. Return `left` (or `right` — they converge to the same value).

**Code**

```python
from math import ceil

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)

        while left < right:
            mid = (left + right) // 2
            total_hours = sum(ceil(p / mid) for p in piles)
            if total_hours <= h:
                right = mid       # mid works — search for something slower
            else:
                left = mid + 1    # mid is too slow — must eat faster

        return left
```

**Complexity**

- **Time: O(n * log(max(piles)))** — Binary search runs O(log(max(piles))) iterations (at most ~30 for max(piles) = 10^9), and each iteration scans all `n` piles.
- **Space: O(1)** — Only a few integer variables.

**When to use this approach**

- **Best when:** The answer space is large (up to 10^9) but feasibility can be checked in O(n). Binary search reduces the problem from billions of candidates to about 30 checks.
- **Avoid when:** The feasibility check itself is expensive (not the case here). Also unnecessary when the answer space is tiny and a linear scan suffices.

---

## Approach Comparison

| Approach | Time | Space | Best For |
|---|---|---|---|
| Brute Force (Linear) | O(n * max(piles)) | O(1) | Correctness verification, tiny inputs |
| Binary Search on Answer | O(n * log(max(piles))) | O(1) | Production solution, large inputs |

---

## Key Takeaway

This problem is the classic example of **binary search on the answer space**. The technique applies whenever you need to find the minimum (or maximum) value satisfying a condition, and the condition is monotonic — once it becomes true, it stays true for all larger values. The pattern is:

1. Identify the search range for the answer (here: `[1, max(piles)]`).
2. Write a feasibility function that checks a candidate in O(n) or similar.
3. Binary search over the range, narrowing to the boundary where feasibility flips.

This same pattern appears in "Split Array Largest Sum" (minimize the maximum subarray sum), "Capacity to Ship Packages" (minimize ship capacity), and many optimization problems where the answer itself is the search target.

---

## Related Problems

- **[1011. Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/)** — Binary search on answer: find minimum ship capacity so all packages ship in D days.
- **[410. Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/)** — Binary search on the answer to minimize the maximum subarray sum when splitting into k parts.
- **[774. Minimize Max Distance to Gas Station](https://leetcode.com/problems/minimize-max-distance-to-gas-station/)** — Binary search on a continuous answer space with a feasibility check.
- **[1283. Find the Smallest Divisor Given a Threshold](https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/)** — Nearly identical structure: binary search over divisor values with a ceiling-division feasibility check.
- **[2064. Minimized Maximum of Products Distributed to Any Store](https://leetcode.com/problems/minimized-maximum-of-products-distributed-to-any-store/)** — Another minimize-the-maximum problem solved by binary search on the answer.
