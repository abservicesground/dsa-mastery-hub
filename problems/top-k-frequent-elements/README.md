# 347. Top K Frequent Elements

> Original baseline solution credit: Gregory Hogg (@gahogg) https://github.com/gahogg/Leetcode-Solutions

## Problem Statement

Given an integer array `nums` and an integer `k`, return the `k` most frequent elements. You may return the answer in any order.

**Constraints:**
- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`
- `k` is in the range `[1, number of unique elements]`
- The answer is guaranteed to be unique
- Your algorithm's time complexity must be better than `O(n log n)`

## Examples

### Example 1
```
Input: nums = [1,1,1,2,2,3], k = 2
Output: [1,2]
Explanation: 1 appears 3 times, 2 appears 2 times. The two most frequent elements are 1 and 2.
```

### Example 2
```
Input: nums = [1], k = 1
Output: [1]
Explanation: Only one element exists, so it is the most frequent.
```

### Example 3
```
Input: nums = [4,4,4,1,1,2,2,2,3], k = 2
Output: [4,2]
Explanation: 4 appears 3 times, 2 appears 3 times, 1 appears 2 times, 3 appears 1 time.
The two most frequent are 4 and 2.
```

## Solutions

### Approach 1: Sort by Frequency

**Intuition:**
Count the frequency of each element, then sort the frequency pairs in descending order and take the first `k` elements. This is the most straightforward approach but does not meet the problem's constraint of being better than `O(n log n)`.

**Algorithm:**
1. Build a frequency map using a hash map.
2. Sort the entries by frequency in descending order.
3. Return the first `k` keys.

**Complexity:**
- Time: `O(n log n)` — dominated by the sort step.
- Space: `O(n)` — for the frequency map.

**When to use:**
When simplicity matters more than performance, or in an interview as a starting point before optimizing.

---

### Approach 2: Min Heap of Size K

**Intuition:**
Instead of sorting all frequencies, maintain a min heap of size `k`. As we iterate through the frequency map, we push elements onto the heap. If the heap exceeds size `k`, we pop the smallest, ensuring only the `k` largest-frequency elements remain.

**Algorithm:**
1. Build a frequency map.
2. Iterate through the map entries. For each entry, push `(frequency, element)` onto a min heap.
3. If the heap size exceeds `k`, pop the minimum.
4. Extract all elements remaining in the heap.

**Complexity:**
- Time: `O(n log k)` — each of the `n` unique elements may trigger a heap push/pop costing `O(log k)`.
- Space: `O(n + k)` — frequency map plus the heap.

**When to use:**
When `k` is much smaller than `n`, giving a meaningful improvement over full sorting. This is the go-to heap-based approach for "top K" style problems.

---

### Approach 3: Bucket Sort

**Intuition:**
The maximum possible frequency of any element is `n` (the length of the array). We can create an array of buckets indexed by frequency (from 0 to `n`). Each bucket holds the elements that appear with that frequency. Then we walk the buckets from highest frequency downward, collecting elements until we have `k`.

**Algorithm:**
1. Build a frequency map.
2. Create a list of `n + 1` empty buckets (index = frequency).
3. Place each element into the bucket corresponding to its frequency.
4. Iterate from the highest bucket index down to 0, collecting elements until `k` are gathered.

**Complexity:**
- Time: `O(n)` — counting, bucketing, and collecting are all linear.
- Space: `O(n)` — for the frequency map and bucket array.

**When to use:**
When optimal linear time is required. This is the best approach for frequency-based "top K" problems because it avoids any sorting or heap overhead entirely.

## Comparison Table

| Approach | Time | Space | Meets Constraint? | Notes |
|---|---|---|---|---|
| Sort by Frequency | O(n log n) | O(n) | No | Simple but too slow per problem requirements |
| Min Heap of Size K | O(n log k) | O(n + k) | Yes | Standard heap pattern for top-K problems |
| Bucket Sort | O(n) | O(n) | Yes | Optimal; exploits bounded frequency range |

## Key Takeaway

**Bucket sort is the ideal tool for frequency-based problems.** When you see "top K frequent" or "sort by frequency," remember that frequencies are bounded by the array length `n`. This bounded range means you can use bucket sort (or counting sort) to achieve `O(n)` time instead of `O(n log n)`. The pattern is: count frequencies with a hash map, then distribute into buckets indexed by frequency.

## Related Problems

- [692. Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) — same idea but with lexicographic tie-breaking
- [451. Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/) — bucket sort on character frequencies
- [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) — similar top-K selection pattern
- [973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) — heap-based top-K variant
