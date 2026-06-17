# Problem: 128. Longest Consecutive Sequence
# Baseline solutions by Gregory Hogg (@gahogg)
# Source: https://github.com/gahogg/Leetcode-Solutions
# Enhanced with additional approaches, comments, and analysis.


# ============================================================================
# Approach 1: Brute Force (Sort-Based)
# Time: O(n log n) — dominated by the sort; linear scan afterward is O(n)
# Space: O(1) auxiliary — in-place sort (Timsort uses O(n) internally)
# ============================================================================

class SortBasedSolution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0  # no elements means no sequence

        nums.sort()  # after sorting, consecutive values are adjacent
        longest = 1
        current_length = 1

        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                continue  # skip duplicates — they don't break or extend the run
            elif nums[i] == nums[i - 1] + 1:
                current_length += 1  # extend the current consecutive run
            else:
                current_length = 1  # gap found — reset the run
            longest = max(longest, current_length)

        return longest


# ============================================================================
# Approach 2: Hash Set with Sequence Start Detection (Optimal)
# Time: O(n) — each element is visited at most twice (once in loop, once in chain)
# Space: O(n) — set stores up to n distinct elements
# ============================================================================

class HashSetSolution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)  # deduplicate and enable O(1) lookups
        longest = 0

        for num in s:
            # only start counting from the beginning of a sequence
            if num - 1 not in s:
                next_num = num + 1
                length = 1
                # extend forward as long as the next consecutive value exists
                while next_num in s:
                    length += 1
                    next_num += 1
                longest = max(longest, length)

        return longest


# ============================================================================
# Approach 3: Union-Find (Disjoint Set Union)
# Time: O(n * alpha(n)) ≈ O(n) amortized — alpha is inverse Ackermann
# Space: O(n) — parent, size arrays, and index mapping
# ============================================================================

class UnionFindSolution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0

        num_set = set(nums)
        num_to_index = {num: i for i, num in enumerate(num_set)}  # map values to indices
        n = len(num_to_index)
        parent = list(range(n))  # each node is its own parent initially
        size = [1] * n  # each component starts with size 1

        def find(x: int) -> int:
            """Find root with path compression (halving)."""
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path halving — skip one level
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            """Union by size — attach smaller tree under larger tree's root."""
            ra, rb = find(a), find(b)
            if ra == rb:
                return  # already in the same component
            if size[ra] < size[rb]:
                ra, rb = rb, ra  # ensure ra is the larger root
            parent[rb] = ra
            size[ra] += size[rb]

        # merge each number with its consecutive neighbor (num + 1) if it exists
        for num in num_set:
            if num + 1 in num_to_index:
                union(num_to_index[num], num_to_index[num + 1])

        return max(size)  # largest component is the longest consecutive sequence


# ============================================================================
# LeetCode submission wrapper — uses the optimal hash set approach
# ============================================================================

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        longest = 0
        for num in s:
            if num - 1 not in s:
                next_num = num + 1
                length = 1
                while next_num in s:
                    length += 1
                    next_num += 1
                longest = max(longest, length)
        return longest
