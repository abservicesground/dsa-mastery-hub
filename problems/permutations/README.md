# 46. Permutations

## Problem Statement

Given an array `nums` of distinct integers, return all possible permutations in any order.

**Constraints:**
- `1 <= nums.length <= 6`
- `-10 <= nums[i] <= 10`
- All integers in `nums` are unique

## Examples

### Example 1

**Input:** `nums = [1, 2, 3]`
**Output:** `[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]`

**Recursion Tree Trace (Backtracking with containment check):**

```
backtrack(sol=[])
├── choose 1 → backtrack(sol=[1])
│   ├── choose 2 → backtrack(sol=[1,2])
│   │   └── choose 3 → backtrack(sol=[1,2,3]) ✓ add to ans
│   └── choose 3 → backtrack(sol=[1,3])
│       └── choose 2 → backtrack(sol=[1,3,2]) ✓ add to ans
├── choose 2 → backtrack(sol=[2])
│   ├── choose 1 → backtrack(sol=[2,1])
│   │   └── choose 3 → backtrack(sol=[2,1,3]) ✓ add to ans
│   └── choose 3 → backtrack(sol=[2,3])
│       └── choose 1 → backtrack(sol=[2,3,1]) ✓ add to ans
└── choose 3 → backtrack(sol=[3])
    ├── choose 1 → backtrack(sol=[3,1])
    │   └── choose 2 → backtrack(sol=[3,1,2]) ✓ add to ans
    └── choose 2 → backtrack(sol=[3,2])
        └── choose 1 → backtrack(sol=[3,2,1]) ✓ add to ans
```

### Example 2

**Input:** `nums = [0, 1]`
**Output:** `[[0,1],[1,0]]`

**Recursion Tree Trace (Backtracking with swap):**

```
backtrack(start=0, nums=[0,1])
├── swap(0,0) → backtrack(start=1, nums=[0,1])
│   └── swap(1,1) → backtrack(start=2) ✓ add [0,1]
└── swap(0,1) → backtrack(start=1, nums=[1,0])
    └── swap(1,1) → backtrack(start=2) ✓ add [1,0]
```

### Example 3

**Input:** `nums = [1]`
**Output:** `[[1]]`

## Solutions

### Approach 1: Backtracking with Containment Check

#### Intuition

Build each permutation one element at a time. At every step, iterate through all numbers and pick any number not already in the current partial solution. When the partial solution reaches the full length, record it as a valid permutation.

The "containment check" (`x not in sol`) is what prevents duplicates within a single permutation. Since `nums` has at most 6 elements, the linear scan through `sol` is cheap in practice.

#### Algorithm

1. Initialize an empty result list `ans` and an empty working list `sol`.
2. Define a recursive function `backtrack()`:
   - **Base case:** if `len(sol) == n`, append a copy of `sol` to `ans` and return.
   - **Recursive case:** for each number `x` in `nums`, if `x` is not already in `sol`, append `x`, recurse, then pop `x` (backtrack).
3. Call `backtrack()` and return `ans`.

#### Code

```python
class Solution:
    def permute(self, nums):
        n = len(nums)
        ans, sol = [], []

        def backtrack():
            if len(sol) == n:
                ans.append(sol[:])
                return
            for x in nums:
                if x not in sol:
                    sol.append(x)
                    backtrack()
                    sol.pop()

        backtrack()
        return ans
```

#### Complexity

- **Time:** O(n * n!) -- there are n! permutations and building each costs O(n) due to the containment check and copying.
- **Space:** O(n) for the recursion stack and `sol` (excluding the output list).

#### When to Use

- When you need a simple, readable solution.
- When n is small (constraints guarantee n <= 6 here).
- When elements may not be indexable or swappable (e.g., working with immutable sequences).

---

### Approach 2: Backtracking with Swap

#### Intuition

Instead of maintaining a separate `sol` list and checking membership, rearrange `nums` in place. Use a pointer `start` to divide the array into two regions: positions `[0, start)` are "fixed" (already chosen for this permutation), and positions `[start, n)` are "available." At each level, swap each available element into the `start` position, recurse with `start + 1`, then swap back.

This eliminates the O(n) containment check at every recursive call, making the per-node work O(1).

#### Algorithm

1. Define a recursive function `backtrack(start)`:
   - **Base case:** if `start == n`, append a copy of `nums` to `ans`.
   - **Recursive case:** for each index `i` from `start` to `n - 1`, swap `nums[start]` with `nums[i]`, recurse with `start + 1`, then swap back.
2. Call `backtrack(0)` and return `ans`.

#### Code

```python
class Solution:
    def permute(self, nums):
        ans = []
        n = len(nums)

        def backtrack(start):
            if start == n:
                ans.append(nums[:])
                return
            for i in range(start, n):
                nums[start], nums[i] = nums[i], nums[start]
                backtrack(start + 1)
                nums[start], nums[i] = nums[i], nums[start]

        backtrack(0)
        return ans
```

#### Complexity

- **Time:** O(n * n!) -- n! permutations, each copied in O(n). The per-node swap work is O(1), slightly faster in practice than approach 1.
- **Space:** O(n) for the recursion stack (excluding the output list). No extra `sol` list needed.

#### When to Use

- When you want to avoid the overhead of membership testing.
- When in-place modification of the input is acceptable.
- As the standard template for permutation generation in interviews.

## Comparison Table

| Aspect | Containment Check | Swap |
|---|---|---|
| Extra data structure | `sol` list | None (in-place) |
| Duplicate avoidance | `x not in sol` -- O(n) per candidate | Swap partitions fixed vs. available -- O(1) |
| Time complexity | O(n * n!) | O(n * n!) |
| Space complexity | O(n) | O(n) |
| Practical speed | Slightly slower due to linear scan | Slightly faster due to O(1) per node |
| Readability | Very clear and beginner-friendly | Requires understanding the swap trick |
| Modifies input? | No | Yes (restored after backtracking) |

## Key Takeaway

The **backtracking permutation template** follows a universal pattern:

```
def backtrack(state):
    if state is complete:
        record solution
        return
    for each choice:
        make choice
        backtrack(next state)
        undo choice          # <-- this is the "backtrack" step
```

For permutations specifically, the two knobs you can turn are (1) how you track which elements are available (containment check, boolean visited array, or swap partition) and (2) whether you build a separate solution list or rearrange in place. The swap approach is the most efficient for arrays of distinct elements and is the go-to template for interviews.

## Related Problems

- [47. Permutations II](https://leetcode.com/problems/permutations-ii/) -- handles duplicates by sorting + skip logic
- [31. Next Permutation](https://leetcode.com/problems/next-permutation/) -- generate only the next lexicographic permutation
- [77. Combinations](https://leetcode.com/problems/combinations/) -- same backtracking template but choosing subsets of size k
- [78. Subsets](https://leetcode.com/problems/subsets/) -- include/exclude backtracking variant
- [39. Combination Sum](https://leetcode.com/problems/combination-sum/) -- backtracking with repetition allowed
