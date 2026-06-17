# ============================================================
# Problem: Gas Station (LeetCode #134)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

# --- Approach 1: Greedy (Single Pass) ---
# Time: O(n) | Space: O(1)
class GreedySolution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        # If total gas < total cost, impossible
        if sum(gas) < sum(cost):
            return -1

        tank = 0
        start = 0
        for i in range(len(gas)):
            tank += gas[i] - cost[i]
            if tank < 0:
                # Can't reach i+1 from start, so try starting from i+1
                tank = 0
                start = i + 1

        return start


# --- LeetCode Submission ---
class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        tank = 0
        start = 0
        for i in range(len(gas)):
            tank += gas[i] - cost[i]
            if tank < 0:
                tank = 0
                start = i + 1
        return start
