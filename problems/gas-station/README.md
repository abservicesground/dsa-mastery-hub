# Gas Station (LeetCode #134)

## Problem Statement

There are n gas stations along a circular route. Station i has `gas[i]` units of gas, and traveling to the next station costs `cost[i]` gas. Starting with an empty tank, return the starting station index if you can complete the circuit, or -1 if impossible. The answer is guaranteed to be unique if it exists.

**Constraints:**
- n == gas.length == cost.length
- 1 ≤ n ≤ 10⁵
- 0 ≤ gas[i], cost[i] ≤ 10⁴

## Examples

**Example 1:**
```
Input: gas = [1,2,3,4,5], cost = [3,4,5,1,2]
Output: 3
Start at station 3: tank = 0+4-1 = 3 → +5-2 = 6 → +1-3 = 4 → +2-4 = 2 → +3-5 = 0. Complete circuit.
```

## Solutions

### Approach 1 — Greedy (Single Pass)

**Intuition**
If total gas ≥ total cost, a solution exists. To find the start: track the current tank. If it goes negative, the start must be after the current station (reset tank and candidate start).

**Algorithm**
1. If sum(gas) < sum(cost), return -1.
2. Track current_tank and start. For each station: add gas[i] - cost[i].
3. If current_tank < 0, reset to 0 and set start = i + 1.

**Code**
```python
def canCompleteCircuit(self, gas, cost):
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
```

**Complexity**
- Time: O(n). Space: O(1).

**When to use this approach**
- Best when: always — optimal greedy solution.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Greedy | O(n) | O(1) | Only approach needed |

## Key Takeaway

Two key observations power this greedy: (1) if total gas ≥ total cost, a solution exists; (2) if you can't reach station i+1 starting from station s, then no station between s and i can be the start either (they'd all fail earlier). This "reset the candidate" pattern appears in many greedy problems.

## Related Problems

- [Jump Game](../jump-game/) — #55 — Greedy feasibility
- [Jump Game II](../jump-game-ii/) — #45
- [Best Time to Buy and Sell Stock II](../best-time-to-buy-and-sell-stock-ii/) — #122
- [Maximum Subarray](../maximum-subarray/) — #53 — Similar "reset when negative" logic
