"""
39. Combination Sum
https://leetcode.com/problems/combination-sum/

Original baseline solutions by Gregory Hogg (@gahogg).
Extended with sorting/pruning approach and detailed comments.
"""

from typing import List


# =============================================================================
# Approach 1: Backtracking with Index Tracking
# Time: O(n^(t/m)) | Space: O(t/m)
# =============================================================================

class BacktrackingSolution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []

        def backtrack(start: int, current: List[int], remaining: int) -> None:
            # Base case: found a valid combination that sums to target
            if remaining == 0:
                result.append(current[:])  # append a copy of the current combination
                return

            # Pruning: overshot the target, no valid combination down this path
            if remaining < 0:
                return

            # Try each candidate from 'start' onward to avoid duplicate combinations
            for i in range(start, len(candidates)):
                current.append(candidates[i])            # choose candidate
                backtrack(i, current, remaining - candidates[i])  # recurse (pass i, not i+1, to allow reuse)
                current.pop()                            # un-choose (backtrack)

        backtrack(0, [], target)
        return result


# =============================================================================
# Approach 2: Backtracking with Sorting and Pruning (Optimal)
# Time: O(n^(t/m)) | Space: O(t/m)
# =============================================================================

class SortAndPruneSolution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()  # sort so we can break early when candidate exceeds remaining
        result = []

        def backtrack(start: int, current: List[int], remaining: int) -> None:
            # Base case: exact match found
            if remaining == 0:
                result.append(current[:])  # store a copy of the valid combination
                return

            for i in range(start, len(candidates)):
                # Early termination: since candidates are sorted, all candidates
                # from index i onward are >= candidates[i], so none can fit
                if candidates[i] > remaining:
                    break

                current.append(candidates[i])            # choose candidate
                backtrack(i, current, remaining - candidates[i])  # recurse allowing reuse
                current.pop()                            # un-choose (backtrack)

        backtrack(0, [], target)
        return result
