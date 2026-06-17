# ============================================================
# Problem: Task Scheduler (LeetCode #621)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import Counter
import heapq

# --- Approach 1: Greedy (Math Formula) ---
# Time: O(t) | Space: O(1)
class MathSolution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        counts = Counter(tasks)
        max_freq = max(counts.values())
        # How many tasks share the maximum frequency
        max_count = sum(1 for v in counts.values() if v == max_freq)
        # (max_freq - 1) full cycles of (n+1) slots + final partial cycle
        return max(len(tasks), (max_freq - 1) * (n + 1) + max_count)


# --- Approach 2: Max-Heap Simulation ---
# Time: O(t * log 26) ≈ O(t) | Space: O(1)
class HeapSolution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        counts = [-v for v in Counter(tasks).values()]
        heapq.heapify(counts)
        time = 0

        while counts:
            cycle = []
            for _ in range(n + 1):
                if counts:
                    cycle.append(heapq.heappop(counts))

            # Push back tasks that still have remaining count
            for remaining in cycle:
                if remaining + 1 < 0:
                    heapq.heappush(counts, remaining + 1)

            # If heap is empty, only count actual tasks; otherwise full cycle
            time += n + 1 if counts else len(cycle)

        return time


# --- LeetCode Submission ---
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        counts = Counter(tasks)
        max_freq = max(counts.values())
        max_count = sum(1 for v in counts.values() if v == max_freq)
        return max(len(tasks), (max_freq - 1) * (n + 1) + max_count)
