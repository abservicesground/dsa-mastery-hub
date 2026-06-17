# 155. Min Stack

## Problem Statement

Design a stack data structure that supports the following operations, each executing in **O(1)** time:

- **push(val)** -- Push an element onto the stack.
- **pop()** -- Remove the element on the top of the stack.
- **top()** -- Retrieve the top element of the stack.
- **getMin()** -- Retrieve the minimum element currently in the stack.

### Constraints

- `-2^31 <= val <= 2^31 - 1`
- At most `3 * 10^4` calls will be made to `push`, `pop`, `top`, and `getMin`.
- `pop`, `top`, and `getMin` will always be called on a **non-empty** stack.

---

## Examples

### Example 1

```
Input:
["MinStack","push","push","push","getMin","pop","top","getMin"]
[[],[-2],[0],[-3],[],[],[],[]]

Output:
[null,null,null,null,-3,null,0,-2]

Explanation:
MinStack minStack = new MinStack();
minStack.push(-2);    // stack: [-2]
minStack.push(0);     // stack: [-2, 0]
minStack.push(-3);    // stack: [-2, 0, -3]
minStack.getMin();    // return -3 (minimum of all elements)
minStack.pop();       // stack: [-2, 0]  (removed -3)
minStack.top();       // return 0 (top element)
minStack.getMin();    // return -2 (minimum after removing -3)
```

### Example 2

```
Input:
["MinStack","push","push","getMin","push","getMin","pop","getMin"]
[[],[1],[2],[],[0],[],[],[]]

Output:
[null,null,null,1,null,0,null,1]

Explanation:
MinStack minStack = new MinStack();
minStack.push(1);     // stack: [1]
minStack.push(2);     // stack: [1, 2]
minStack.getMin();    // return 1 (1 < 2)
minStack.push(0);     // stack: [1, 2, 0]
minStack.getMin();    // return 0 (0 is the new minimum)
minStack.pop();       // stack: [1, 2]  (removed 0)
minStack.getMin();    // return 1 (minimum reverts to 1)
```

---

## Solutions

### Approach 1: Two Stacks (Main + Min Tracking)

#### Intuition

The challenge is that `getMin` must run in O(1), but the minimum can change whenever we push or pop. A naive approach would scan the entire stack each time, costing O(n).

The key insight is to maintain a **second stack** that mirrors the main stack but always holds the current minimum at its top. Every time we push a value, we also push the lesser of that value and the current minimum onto the min stack. When we pop, we pop from both stacks in lockstep, so the min stack's top always reflects the minimum of the remaining elements.

#### Algorithm

1. **push(val):** Append `val` to the main stack. If the min stack is empty, push `val` onto it; otherwise push `min(val, min_stack[-1])`.
2. **pop():** Pop from both the main stack and the min stack.
3. **top():** Return the top of the main stack.
4. **getMin():** Return the top of the min stack.

#### Code

```python
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack:
            self.min_stack.append(val)
        elif self.min_stack[-1] < val:
            self.min_stack.append(self.min_stack[-1])
        else:
            self.min_stack.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
```

#### Complexity

| Metric | Value |
|--------|-------|
| Time   | O(1) per operation |
| Space  | O(n) -- two stacks of equal length |

#### When to Use

- When clarity and debuggability matter -- you can inspect each stack independently.
- When you want the most straightforward implementation for interviews.

---

### Approach 2: Single Stack with Tuples (val, current_min)

#### Intuition

Instead of maintaining two separate stacks, we can store a **tuple `(val, current_min)`** at every position in a single stack. Each entry records the value pushed and the minimum of the entire stack at the time of that push. This way, `getMin` simply reads the second element of the top tuple.

#### Algorithm

1. **push(val):** If the stack is empty, push `(val, val)`. Otherwise compute `new_min = min(val, stack[-1][1])` and push `(val, new_min)`.
2. **pop():** Pop the top tuple.
3. **top():** Return `stack[-1][0]` (the value component).
4. **getMin():** Return `stack[-1][1]` (the min component).

#### Code

```python
class MinStack:
    def __init__(self):
        self.stack = []  # each element is (value, current_minimum)

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append((val, val))
        else:
            current_min = min(val, self.stack[-1][1])
            self.stack.append((val, current_min))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
```

#### Complexity

| Metric | Value |
|--------|-------|
| Time   | O(1) per operation |
| Space  | O(n) -- one stack storing tuples of size 2 |

#### When to Use

- When you prefer a single data structure and fewer moving parts.
- When you want slightly simpler push/pop logic (no need to synchronize two stacks).

---

## Comparison Table

| Aspect | Two Stacks | Single Stack with Tuples |
|--------|-----------|--------------------------|
| Data structures | 2 lists | 1 list of tuples |
| Push logic | Append to both stacks | Append one tuple |
| Pop logic | Pop from both stacks | Pop one tuple |
| Memory layout | Two separate arrays | One array of 2-element tuples |
| Debuggability | Easy -- inspect each stack | Slightly less obvious at a glance |
| Time complexity | O(1) per operation | O(1) per operation |
| Space complexity | O(n) | O(n) |

---

## Key Takeaway

The core trick behind Min Stack is **snapshotting the minimum at every stack level**. Whether you use a parallel min stack or embed the snapshot inside each entry as a tuple, you are trading O(n) extra space to guarantee O(1) minimum retrieval. This pattern of "caching derived state alongside data" appears frequently in stack and queue design problems.

---

## Related Problems

- **716. Max Stack** -- similar idea but track the maximum; deletion of the max adds complexity.
- **232. Implement Queue using Stacks** -- another design problem combining basic data structures.
- **225. Implement Stack using Queues** -- inverse of the queue problem; same design-thinking skill.
- **239. Sliding Window Maximum** -- tracking extremes over a changing window, using a deque.
