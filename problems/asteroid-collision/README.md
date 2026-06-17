# Asteroid Collision (LeetCode #735)

## Problem Statement

Given an array of integers representing asteroids in a row. Positive = moving right, negative = moving left. Equal size = both explode. Find the state after all collisions.

**Constraints:**
- 2 ≤ asteroids.length ≤ 10⁴
- -1000 ≤ asteroids[i] ≤ 1000, asteroids[i] ≠ 0

## Examples

**Example 1:**
```
Input: asteroids = [5,10,-5]
Output: [5,10]
10 and -5 collide: 10 survives.
```

## Solutions

### Approach 1 — Stack

**Intuition**
Push asteroids onto a stack. Collision happens only when stack top is positive and current is negative. Handle the three collision outcomes: current destroys top, top destroys current, both destroyed.

**Code**
```python
def asteroidCollision(self, asteroids):
    stack = []
    for ast in asteroids:
        alive = True
        while alive and stack and ast < 0 < stack[-1]:
            if stack[-1] < -ast:
                stack.pop()
            elif stack[-1] == -ast:
                stack.pop()
                alive = False
            else:
                alive = False
        if alive:
            stack.append(ast)
    return stack
```

**Complexity**
- Time: O(n). Space: O(n).

## Key Takeaway

The stack naturally models the collision process. Only right-moving (positive top) vs left-moving (negative current) creates a collision. The while loop handles chain reactions where a large negative asteroid destroys multiple smaller positives.

## Related Problems

- [Valid Parentheses](../valid-parentheses/) — #20 — Stack
- [Daily Temperatures](../daily-temperatures/) — #739
