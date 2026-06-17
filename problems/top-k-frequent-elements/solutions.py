# 347. Top K Frequent Elements
# Original baseline solution credit: Gregory Hogg (@gahogg) https://github.com/gahogg/Leetcode-Solutions

from collections import Counter
import heapq
from typing import List


# ---------------------------------------------------------------------------
# Approach 1: Sort by Frequency
# ---------------------------------------------------------------------------
# Intuition: Count frequencies, sort them, take the top k.
# Time:  O(n log n) — sorting dominates
# Space: O(n)       — frequency map
# Note:  Does NOT meet the problem constraint of better than O(n log n).
#        Included as a baseline / starting point.
# ---------------------------------------------------------------------------
class SortByFrequencySolution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Step 1: Build a frequency map
        frequency_map = Counter(nums)

        # Step 2: Sort elements by their frequency in descending order
        sorted_by_freq = sorted(frequency_map.keys(), key=lambda x: frequency_map[x], reverse=True)

        # Step 3: Return the first k elements
        return sorted_by_freq[:k]


# ---------------------------------------------------------------------------
# Approach 2: Min Heap of Size K
# ---------------------------------------------------------------------------
# Intuition: Maintain a min heap of size k. As we scan the frequency map,
#            push each (freq, element) pair. If the heap grows beyond k,
#            pop the smallest — this guarantees only the k highest-frequency
#            elements remain at the end.
# Time:  O(n log k) — each push/pop is O(log k), done for up to n unique elements
# Space: O(n + k)   — frequency map + heap
# When to use: k << n for a meaningful speedup over full sorting.
# ---------------------------------------------------------------------------
class MinHeapSolution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Step 1: Build a frequency map
        frequency_map = Counter(nums)

        # Step 2: Use a min heap of size k
        # heapq.nlargest internally uses a min heap of size k
        # but we can also do it manually for clarity:
        min_heap = []
        for element, freq in frequency_map.items():
            heapq.heappush(min_heap, (freq, element))
            # If heap exceeds size k, remove the element with smallest frequency
            if len(min_heap) > k:
                heapq.heappop(min_heap)

        # Step 3: Extract elements from the heap (order doesn't matter)
        return [element for freq, element in min_heap]


# ---------------------------------------------------------------------------
# Approach 3: Bucket Sort
# ---------------------------------------------------------------------------
# Intuition: The maximum frequency of any element is n (the array length).
#            Create n+1 buckets where bucket[i] holds elements appearing
#            exactly i times. Walk buckets from high to low, collecting
#            elements until we have k.
# Time:  O(n) — counting, bucketing, and collecting are all linear
# Space: O(n) — frequency map + bucket array
# When to use: Optimal approach; always prefer this for frequency top-K.
# ---------------------------------------------------------------------------
class BucketSortSolution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Step 1: Build a frequency map
        frequency_map = Counter(nums)

        # Step 2: Create buckets indexed by frequency (0 through n)
        n = len(nums)
        buckets = [[] for _ in range(n + 1)]

        # Step 3: Place each element into the bucket matching its frequency
        for element, freq in frequency_map.items():
            buckets[freq].append(element)

        # Step 4: Collect elements from highest frequency bucket downward
        result = []
        for freq in range(n, 0, -1):  # Walk from frequency n down to 1
            for element in buckets[freq]:
                result.append(element)
                if len(result) == k:
                    return result

        return result  # Should not reach here given valid input


# ---------------------------------------------------------------------------
# Default solution (uses the optimal Bucket Sort approach)
# ---------------------------------------------------------------------------
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        return BucketSortSolution().topKFrequent(nums, k)


# ---------------------------------------------------------------------------
# Test cases
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_cases = [
        # (nums, k, expected_set)
        ([1, 1, 1, 2, 2, 3], 2, {1, 2}),
        ([1], 1, {1}),
        ([4, 4, 4, 1, 1, 2, 2, 2, 3], 2, {4, 2}),
        ([1, 2], 2, {1, 2}),
        ([3, 3, 3, 3, 1, 1, 2], 1, {3}),
    ]

    solutions = [
        ("Sort by Frequency", SortByFrequencySolution()),
        ("Min Heap (size k)", MinHeapSolution()),
        ("Bucket Sort", BucketSortSolution()),
    ]

    for name, solver in solutions:
        print(f"\n--- {name} ---")
        all_passed = True
        for i, (nums, k, expected) in enumerate(test_cases):
            result = set(solver.topKFrequent(nums, k))
            status = "PASS" if result == expected else "FAIL"
            if status == "FAIL":
                all_passed = False
            print(f"  Test {i + 1}: {status} | Input: nums={nums}, k={k} | Output: {result}")
        print(f"  {'All tests passed!' if all_passed else 'Some tests failed.'}")
