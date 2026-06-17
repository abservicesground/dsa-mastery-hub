# Car Fleet (LeetCode #853)

## Problem Statement

There are n cars going to the same destination at mile `target`. Given arrays `position` and `speed`, a car fleet is formed when a faster car catches up to a slower car ahead — they then travel at the slower speed. Return the number of car fleets that arrive at the destination.

**Constraints:**
- n == position.length == speed.length
- 1 ≤ n ≤ 10⁵
- 0 < target ≤ 10⁶
- All positions are unique

## Examples

**Example 1:**
```
Input: target = 12, position = [10,8,0,5,3], speed = [2,4,1,1,3]
Output: 3
Car at 10: arrives at time 1
Car at 8: arrives at time 1 → merges with car at 10, fleet of 2
Car at 5: arrives at time 7/1 = 7
Car at 3: arrives at time 3 → catches car at 5, fleet of 2
Car at 0: arrives at time 12 → doesn't catch fleet at 5
Fleets: {10,8}, {5,3}, {0} = 3
```

## Solutions

### Approach 1 — Sort + Stack

**Intuition**
Sort cars by position (closest to target first). Compute arrival time for each car. If a car behind arrives later than the car ahead, it can't catch up — it forms a new fleet. Use a stack of arrival times: only push if the new time exceeds the stack top.

**Code**
```python
def carFleet(self, target, position, speed):
    cars = sorted(zip(position, speed), reverse=True)
    stack = []
    for pos, spd in cars:
        arrival = (target - pos) / spd
        if not stack or arrival > stack[-1]:
            stack.append(arrival)
    return len(stack)
```

**Complexity**
- Time: O(n log n) for sort. Space: O(n).

**When to use this approach**
- Best when: always — clean monotonic stack application.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Sort + Stack | O(n log n) | O(n) | Only approach needed |

## Key Takeaway

Sort by position, compute arrival times, and use a stack to track distinct fleets. A car forms a new fleet if and only if its arrival time exceeds that of the car ahead. This is a monotonic stack problem in disguise — the stack maintains a non-increasing sequence of arrival times.

## Related Problems

- [Daily Temperatures](../daily-temperatures/) — #739 — Monotonic stack
- [Largest Rectangle in Histogram](../largest-rectangle-in-histogram/) — #84
- [Evaluate Reverse Polish Notation](../evaluate-reverse-polish-notation/) — #150
