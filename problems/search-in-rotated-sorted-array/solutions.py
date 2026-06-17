# 33. Search in Rotated Sorted Array
# Original baseline solution credit: Gregory Hogg (@gahogg) https://github.com/gahogg/Leetcode-Solutions

from typing import List


# ---------------------------------------------------------------------------
# Approach 1: Two-Pass — Find Pivot, Then Binary Search
# ---------------------------------------------------------------------------
# Intuition: First locate the pivot (index of the minimum element) using
#            binary search. Then determine which sorted half the target
#            belongs to and run a standard binary search on that half.
# Time:  O(log n) — two binary searches
# Space: O(1)     — constant extra space
# When to use: When clarity matters; each pass is simple to reason about.
# ---------------------------------------------------------------------------
class TwoPassBinarySearchSolution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)

        # --- Pass 1: Find the pivot (index of the minimum element) ---
        left, right = 0, n - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                # Minimum must be in the right portion (excluding mid)
                left = mid + 1
            else:
                # Minimum is at mid or in the left portion
                right = mid
        pivot = left  # Index of the smallest element

        # --- Determine which sorted half to search ---
        # The array is split into two sorted subarrays:
        #   Left half:  nums[0 .. pivot-1]
        #   Right half: nums[pivot .. n-1]
        if target >= nums[pivot] and target <= nums[n - 1]:
            # Target is in the right sorted half
            left, right = pivot, n - 1
        else:
            # Target is in the left sorted half
            left, right = 0, pivot - 1

        # --- Pass 2: Standard binary search on the chosen half ---
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return -1  # Target not found


# ---------------------------------------------------------------------------
# Approach 2: One-Pass Modified Binary Search
# ---------------------------------------------------------------------------
# Intuition: At every step of binary search, at least one half (left or
#            right of mid) is guaranteed to be sorted. Check which half
#            is sorted, then decide if the target lies within that sorted
#            range to choose the search direction.
# Time:  O(log n) — single binary search
# Space: O(1)     — constant extra space
# When to use: Preferred in interviews; elegant single-pass solution.
# ---------------------------------------------------------------------------
class OnePassBinarySearchSolution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            # Found the target
            if nums[mid] == target:
                return mid

            # Check which half is sorted
            if nums[left] <= nums[mid]:
                # --- Left half [left..mid] is sorted ---
                if nums[left] <= target < nums[mid]:
                    # Target falls within the sorted left half
                    right = mid - 1
                else:
                    # Target must be in the right half
                    left = mid + 1
            else:
                # --- Right half [mid..right] is sorted ---
                if nums[mid] < target <= nums[right]:
                    # Target falls within the sorted right half
                    left = mid + 1
                else:
                    # Target must be in the left half
                    right = mid - 1

        return -1  # Target not found


# ---------------------------------------------------------------------------
# Default solution (uses the optimal One-Pass approach)
# ---------------------------------------------------------------------------
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return OnePassBinarySearchSolution().search(nums, target)


# ---------------------------------------------------------------------------
# Test cases
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_cases = [
        # (nums, target, expected)
        ([4, 5, 6, 7, 0, 1, 2], 0, 4),
        ([4, 5, 6, 7, 0, 1, 2], 3, -1),
        ([1], 0, -1),
        ([1], 1, 0),
        ([3, 1], 1, 1),
        ([3, 1], 3, 0),
        ([5, 1, 2, 3, 4], 1, 1),
        ([1, 2, 3, 4, 5], 3, 2),  # No rotation
        ([2, 1], 1, 1),
        ([4, 5, 6, 7, 8, 1, 2, 3], 8, 4),
    ]

    solutions = [
        ("Two-Pass (Pivot + Binary Search)", TwoPassBinarySearchSolution()),
        ("One-Pass Modified Binary Search", OnePassBinarySearchSolution()),
    ]

    for name, solver in solutions:
        print(f"\n--- {name} ---")
        all_passed = True
        for i, (nums, target, expected) in enumerate(test_cases):
            result = solver.search(nums, target)
            status = "PASS" if result == expected else "FAIL"
            if status == "FAIL":
                all_passed = False
            print(f"  Test {i + 1}: {status} | nums={nums}, target={target} | Expected: {expected}, Got: {result}")
        print(f"  {'All tests passed!' if all_passed else 'Some tests failed.'}")
