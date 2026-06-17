# LeetCode 53. Maximum Subarray
# Original baseline solution credit: Gregory Hogg (@gahogg)
# Additional approaches and annotations added for study reference.

from typing import List


# ---------------------------------------------------------------------------
# Approach 1: Brute Force -- O(n^2) time, O(1) space
# ---------------------------------------------------------------------------
class BruteForceSolution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = float('-inf')

        for i in range(len(nums)):
            curr_sum = 0  # running sum for subarrays starting at index i
            for j in range(i, len(nums)):
                curr_sum += nums[j]           # extend subarray to include nums[j]
                max_sum = max(max_sum, curr_sum)  # update global best

        return max_sum


# ---------------------------------------------------------------------------
# Approach 2: Kadane's Algorithm -- O(n) time, O(1) space
# ---------------------------------------------------------------------------
class KadaneSolution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = float('-inf')  # global maximum (handles all-negative arrays)
        curr_sum = 0             # running sum of the current subarray candidate

        for i in range(len(nums)):
            curr_sum += nums[i]               # extend the current subarray
            max_sum = max(max_sum, curr_sum)   # update global best before reset check
            if curr_sum < 0:
                curr_sum = 0  # negative prefix can only hurt; start fresh

        return max_sum


# ---------------------------------------------------------------------------
# Approach 3: Divide and Conquer -- O(n log n) time, O(log n) space
# ---------------------------------------------------------------------------
class DivideAndConquerSolution:
    def maxSubArray(self, nums: List[int]) -> int:
        def solve(left: int, right: int) -> int:
            # Base case: single element
            if left == right:
                return nums[left]

            mid = (left + right) // 2

            # Recurse on left and right halves
            left_max = solve(left, mid)
            right_max = solve(mid + 1, right)

            # Compute the best subarray that crosses the midpoint.
            # Expand leftward from mid to find the best left component.
            left_cross = float('-inf')
            running = 0
            for i in range(mid, left - 1, -1):  # mid down to left, inclusive
                running += nums[i]
                left_cross = max(left_cross, running)

            # Expand rightward from mid+1 to find the best right component.
            right_cross = float('-inf')
            running = 0
            for i in range(mid + 1, right + 1):  # mid+1 up to right, inclusive
                running += nums[i]
                right_cross = max(right_cross, running)

            cross_max = left_cross + right_cross  # combine both halves

            return max(left_max, right_max, cross_max)

        return solve(0, len(nums) - 1)


# ---------------------------------------------------------------------------
# Quick validation
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_cases = [
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
        ([-3, -2, -1, -4], -1),
        ([5, 4, -1, 7, 8], 23),
        ([1], 1),
    ]

    solutions = [
        ("Brute Force", BruteForceSolution()),
        ("Kadane's Algorithm", KadaneSolution()),
        ("Divide and Conquer", DivideAndConquerSolution()),
    ]

    for name, sol in solutions:
        print(f"\n{name}:")
        for nums, expected in test_cases:
            result = sol.maxSubArray(nums)
            status = "PASS" if result == expected else "FAIL"
            print(f"  {status} | nums={nums} | expected={expected}, got={result}")
