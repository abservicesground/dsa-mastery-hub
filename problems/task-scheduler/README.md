# Task Scheduler (LeetCode #621)

## Problem Statement

Given an array of CPU tasks (uppercase letters) and a cooldown period `n`, return the minimum number of intervals the CPU needs to complete all tasks. The same task must have at least n intervals between executions. The CPU can be idle during cooldown.

**Constraints:**
- 1 ≤ tasks.length ≤ 10⁴
- tasks[i] is uppercase English letter
- 0 ≤ n ≤ 100

## Examples

**Example 1:**
```
Input: tasks = ["A","A","A","B","B","B"], n = 2
Output: 8
A → B → idle → A → B → idle → A → B
```

**Example 2:**
```
Input: tasks = ["A","A","A","B","B","B"], n = 0
Output: 6
No cooldown needed.
```

## Solutions

### Approach 1 — Greedy (Math Formula)

**Intuition**
The most frequent task determines the structure. If max frequency is f, we need (f-1) groups of size (n+1), plus a final partial group with all tasks having frequency f. Answer = max(len(tasks), (f-1)*(n+1) + count_of_max_freq).

**Code**
```python
def leastInterval(self, tasks, n):
    from collections import Counter
    counts = Counter(tasks)
    max_freq = max(counts.values())
    max_count = sum(1 for v in counts.values() if v == max_freq)
    return max(len(tasks), (max_freq - 1) * (n + 1) + max_count)
```

**Complexity**
- Time: O(t) where t = len(tasks). Space: O(1) — 26 letters max.

**When to use this approach**
- Best when: optimal O(t) with no simulation needed.

---

### Approach 2 — Max-Heap Simulation

**Intuition**
Use a max-heap of remaining counts. Each round: pop up to n+1 tasks from the heap (most frequent first), process them, push back decremented counts. Count total intervals including idle slots.

**Code**
```python
def leastInterval(self, tasks, n):
    from collections import Counter
    import heapq
    counts = [-v for v in Counter(tasks).values()]
    heapq.heapify(counts)
    time = 0
    while counts:
        cycle = []
        for _ in range(n + 1):
            if counts:
                cycle.append(heapq.heappop(counts))
        for remaining in cycle:
            if remaining + 1 < 0:
                heapq.heappush(counts, remaining + 1)
        time += n + 1 if counts else len(cycle)
    return time
```

**Complexity**
- Time: O(t log 26) ≈ O(t). Space: O(1).

**When to use this approach**
- Best when: need to understand the actual scheduling order.
- Avoid when: just need the count — math formula is simpler.

## Approach Comparison

| Approach | Time | Space | Best For |
|----------|------|-------|----------|
| Math Formula | O(t) | O(1) | Optimal, clean |
| Max-Heap | O(t) | O(1) | Simulation, understanding order |

## Key Takeaway

The key insight is that the most frequent task creates "slots" that must be filled. The formula (max_freq - 1) * (n + 1) + count_of_max_freq computes the minimum intervals from this slot structure. If total tasks exceed this, no idle time is needed.

## Related Problems

- [Reorganize String](https://leetcode.com/problems/reorganize-string/) — #767
- [Top K Frequent Elements](../top-k-frequent-elements/) — #347
- [Kth Largest Element in an Array](../kth-largest-element-in-an-array/) — #215
