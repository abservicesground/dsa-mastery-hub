# ============================================================================
# 155. Min Stack
# ============================================================================
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================================


# ---------------------------------------------------------------------------
# Approach 1: Two Stacks (Main + Min Tracking)
# ---------------------------------------------------------------------------
# Maintain a second stack that always holds the current minimum at its top.
# On every push, mirror the minimum so both stacks stay in sync.
# ---------------------------------------------------------------------------

class MinStackTwoStacks:
    def __init__(self):
        self.main_stack = []       # holds all pushed values
        self.min_stack = []        # top always equals current minimum

    def push(self, val: int) -> None:
        self.main_stack.append(val)

        if not self.min_stack:
            # first element is the minimum by default
            self.min_stack.append(val)
        elif self.min_stack[-1] < val:
            # new value is larger; carry forward the existing minimum
            self.min_stack.append(self.min_stack[-1])
        else:
            # new value is the new minimum (or equal to it)
            self.min_stack.append(val)

    def pop(self) -> None:
        # pop from both stacks to keep them in lockstep
        self.main_stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.main_stack[-1]

    def getMin(self) -> int:
        # the top of min_stack is always the current minimum
        return self.min_stack[-1]

# Time Complexity:  O(1) per operation
# Space Complexity: O(n) -- two stacks of equal length


# ---------------------------------------------------------------------------
# Approach 2: Single Stack with Tuples (val, current_min)
# ---------------------------------------------------------------------------
# Store (value, current_minimum) at each position so getMin is a simple
# tuple lookup -- no second data structure needed.
# ---------------------------------------------------------------------------

class MinStackTuples:
    def __init__(self):
        self.stack = []  # each element is (value, current_minimum)

    def push(self, val: int) -> None:
        if not self.stack:
            # first element: the minimum is the value itself
            self.stack.append((val, val))
        else:
            # compute the new running minimum
            current_min = min(val, self.stack[-1][1])
            self.stack.append((val, current_min))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        # index 0 of the tuple is the actual value
        return self.stack[-1][0]

    def getMin(self) -> int:
        # index 1 of the tuple is the snapshotted minimum
        return self.stack[-1][1]

# Time Complexity:  O(1) per operation
# Space Complexity: O(n) -- one stack storing 2-element tuples
