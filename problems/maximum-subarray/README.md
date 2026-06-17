# 53. Maximum Subarray

## Problem Statement

Given an integer array `nums`, find the contiguous subarray (containing at least one element) that has the largest sum, and return that sum.

**Constraints:**
- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

## Examples

### Example 1

```
Input: nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6

Trace (Kadane's Algorithm):
  i=0: num=-2, curr_sum=-2, max_sum=-2, curr_sum<0 so reset to 0
  i=1: num= 1, curr_sum= 1, max_sum= 1
  i=2: num=-3, curr_sum=-2, max_sum= 1, curr_sum<0 so reset to 0
  i=3: num= 4, curr_sum= 4, max_sum= 4
  i=4: num=-1, curr_sum= 3, max_sum= 4
  i=5: num= 2, curr_sum= 5, max_sum= 5
  i=6: num= 1, curr_sum= 6, max_sum= 6
  i=7: num=-5, curr_sum= 1, max_sum= 6
  i=8: num= 4, curr_sum= 5, max_sum= 6

  The subarray [4, -1, 2, 1] produces the maximum sum of 6.
```

### Example 2

```
Input: nums = [-3, -2, -1, -4]
Output: -1

Trace (Kadane's Algorithm):
  i=0: num=-3, curr_sum=-3, max_sum=-3, curr_sum<0 so reset to 0
  i=1: num=-2, curr_sum=-2, max_sum=-2, curr_sum<0 so reset to 0
  i=2: num=-1, curr_sum=-1, max_sum=-1, curr_sum<0 so reset to 0
  i=3: num=-4, curr_sum=-4, max_sum=-1, curr_sum<0 so reset to 0

  All elements are negative, so the maximum subarray is the single element [-1].
```

### Example 3

```
Input: nums = [5, 4, -1, 7, 8]
Output: 23

Trace (Kadane's Algorithm):
  i=0: num= 5, curr_sum= 5, max_sum= 5
  i=1: num= 4, curr_sum= 9, max_sum= 9
  i=2: num=-1, curr_sum= 8, max_sum= 9
  i=3: num= 7, curr_sum=15, max_sum=15
  i=4: num= 8, curr_sum=23, max_sum=23

  The entire array is the maximum subarray with sum 23.
```

## Solutions

### Approach 1 -- Brute Force

**Intuition**

Check every possible contiguous subarray by fixing a start index and iterating through all end indices. Track the maximum sum seen across all subarrays. This is the most direct translation of the problem statement into code.

**Algorithm**

1. For each starting index `i` from `0` to `n-1`:
   - Initialize a running sum to `0`.
   - For each ending index `j` from `i` to `n-1`:
     - Add `nums[j]` to the running sum.
     - Update the global maximum if the running sum exceeds it.
2. Return the global maximum.

The inner loop incrementally extends the subarray by one element, so computing each subarray sum takes O(1) additional work (not O(j-i+1)), giving O(n^2) total rather than O(n^3).

**Code**

```python
def maxSubArray(self, nums: List[int]) -> int:
    max_sum = float('-inf')
    for i in range(len(nums)):
        curr_sum = 0
        for j in range(i, len(nums)):
            curr_sum += nums[j]
            max_sum = max(max_sum, curr_sum)
    return max_sum
```

**Complexity**

- **Time: O(n^2)** -- The outer loop runs `n` times. For each iteration, the inner loop runs up to `n - i` times. The total number of iterations is `n + (n-1) + ... + 1 = n(n+1)/2`, which is O(n^2).
- **Space: O(1)** -- Only two scalar variables (`max_sum`, `curr_sum`) are used regardless of input size.

**When to use this approach**

Use brute force only when the input size is small (n < ~5,000) and you need a quick, obviously correct implementation. It is also useful as a reference solution to verify the correctness of optimized approaches during testing.

---

### Approach 2 -- Kadane's Algorithm

**Intuition**

At each position, the maximum subarray ending here either extends the previous subarray or starts fresh at the current element. If the accumulated sum becomes negative, it would only drag down any future subarray, so we discard it and start a new subarray from the next element. This greedy choice is optimal because a negative prefix can never improve a sum.

**Algorithm**

1. Initialize `max_sum` to negative infinity and `curr_sum` to `0`.
2. For each element in the array:
   - Add the element to `curr_sum`.
   - Update `max_sum` if `curr_sum` exceeds it.
   - If `curr_sum` drops below `0`, reset it to `0` (start a new subarray from the next element).
3. Return `max_sum`.

**Code**

```python
def maxSubArray(self, nums: List[int]) -> int:
    max_sum = float('-inf')
    curr_sum = 0
    for i in range(len(nums)):
        curr_sum += nums[i]
        max_sum = max(max_sum, curr_sum)
        if curr_sum < 0:
            curr_sum = 0
    return max_sum
```

**Complexity**

- **Time: O(n)** -- Single pass through the array. Each element is visited exactly once, and the operations per element (addition, comparison, conditional reset) are all O(1).
- **Space: O(1)** -- Two scalar variables are maintained. No additional data structures are allocated.

**When to use this approach**

Use Kadane's algorithm as the default choice for maximum subarray problems. It is optimal in both time and space and handles all edge cases (all negatives, single element, entire array). Prefer it in interviews unless the problem explicitly requires divide and conquer, or when the problem is a variant (e.g., circular subarray, exactly k elements) that demands a different technique.

---

### Approach 3 -- Divide and Conquer

**Intuition**

Split the array in half. The maximum subarray either lies entirely in the left half, entirely in the right half, or crosses the midpoint. Recursively solve the left and right halves, then compute the best crossing subarray by expanding outward from the midpoint in both directions. Return the maximum of all three candidates.

**Algorithm**

1. **Base case:** If the subarray has one element, return that element.
2. **Divide:** Find the midpoint and recursively compute the maximum subarray sum for the left half and the right half.
3. **Crossing subarray:**
   - Starting from `mid`, scan left to find the maximum prefix sum ending at `mid`.
   - Starting from `mid + 1`, scan right to find the maximum suffix sum starting at `mid + 1`.
   - The crossing sum is the sum of these two.
4. **Combine:** Return the maximum of left result, right result, and crossing sum.

**Code**

```python
def maxSubArray(self, nums: List[int]) -> int:
    def solve(left, right):
        if left == right:
            return nums[left]

        mid = (left + right) // 2

        # Maximum subarray in left half
        left_max = solve(left, mid)
        # Maximum subarray in right half
        right_max = solve(mid + 1, right)

        # Maximum subarray crossing the midpoint
        # Expand leftward from mid
        left_cross = float('-inf')
        running = 0
        for i in range(mid, left - 1, -1):
            running += nums[i]
            left_cross = max(left_cross, running)

        # Expand rightward from mid + 1
        right_cross = float('-inf')
        running = 0
        for i in range(mid + 1, right + 1):
            running += nums[i]
            right_cross = max(right_cross, running)

        cross_max = left_cross + right_cross

        return max(left_max, right_max, cross_max)

    return solve(0, len(nums) - 1)
```

**Complexity**

- **Time: O(n log n)** -- The recurrence is T(n) = 2T(n/2) + O(n). At each level of recursion, we do O(n) total work computing crossing subarrays (each call scans its subarray). There are log(n) levels of recursion, giving O(n log n) by the Master Theorem (Case 2, a=2, b=2, k=1).
- **Space: O(log n)** -- The recursion depth is log(n), and each stack frame uses O(1) space. No auxiliary arrays are allocated.

**When to use this approach**

Use divide and conquer when the interviewer explicitly asks for it (the problem follow-up says "try a divide and conquer approach"), or when the problem requires computing additional information during the merge step (e.g., maximum subarray with the constraint that you must split at certain points). It also demonstrates mastery of the divide and conquer paradigm for educational purposes.

## Approach Comparison

| Approach | Time | Space | Optimal? | Implementation Difficulty |
|---|---|---|---|---|
| Brute Force | O(n^2) | O(1) | No | Trivial |
| Kadane's Algorithm | O(n) | O(1) | Yes | Easy |
| Divide and Conquer | O(n log n) | O(log n) | No | Moderate |

## Key Takeaway

Kadane's algorithm is a textbook example of how a greedy/dynamic programming insight eliminates redundant computation. The core principle -- "a negative running sum can never help a future subarray, so reset it" -- reduces an O(n^2) search space to a single O(n) pass. This same pattern of tracking a running aggregate and conditionally resetting it appears in many array problems (maximum product subarray, best time to buy and sell stock, longest substring without repeating characters).

## Related Problems

- **152. Maximum Product Subarray** -- Same structure, but multiplication introduces sign-flipping: you must track both the current max and current min because a negative times a negative becomes positive.
- **121. Best Time to Buy and Sell Stock** -- Equivalent to maximum subarray on the array of daily price differences. Kadane's algorithm applies directly.
- **918. Maximum Sum Circular Subarray** -- Extension where the array wraps around. Solve by taking the max of the standard Kadane result and `total_sum - minimum_subarray_sum`.
- **1186. Maximum Subarray Sum with One Deletion** -- Variant requiring two DP states: max subarray ending here with no deletion, and max subarray ending here with one deletion used.
