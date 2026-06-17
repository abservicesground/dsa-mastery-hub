# ============================================================
# Problem: Merge Sorted Array (LeetCode #88)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Three Pointers (Merge from End) ---
# Time: O(m + n) | Space: O(1)
class ThreePointerSolution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        p1 = m - 1       # Pointer to last real element in nums1
        p2 = n - 1       # Pointer to last element in nums2
        write = m + n - 1  # Write position from the end

        while p1 >= 0 and p2 >= 0:
            if nums1[p1] > nums2[p2]:
                nums1[write] = nums1[p1]
                p1 -= 1
            else:
                nums1[write] = nums2[p2]
                p2 -= 1
            write -= 1

        # If nums2 has remaining elements, copy them
        # (if nums1 has remaining elements, they're already in place)
        nums1[:p2 + 1] = nums2[:p2 + 1]


# --- Approach 2: Sort After Copy ---
# Time: O((m+n) log(m+n)) | Space: O(1)
class SortSolution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        nums1[m:] = nums2
        nums1.sort()


# --- LeetCode Submission ---
class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        p1, p2, write = m - 1, n - 1, m + n - 1
        while p1 >= 0 and p2 >= 0:
            if nums1[p1] > nums2[p2]:
                nums1[write] = nums1[p1]
                p1 -= 1
            else:
                nums1[write] = nums2[p2]
                p2 -= 1
            write -= 1
        nums1[:p2 + 1] = nums2[:p2 + 1]
