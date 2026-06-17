# ============================================================
# Problem: Maximum Frequency Stack (LeetCode #895)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import defaultdict

# --- Approach 1: Frequency Map + Stack of Stacks ---
# Time: O(1) push/pop | Space: O(n)
class FreqStack:
    def __init__(self):
        self.freq = defaultdict(int)       # val → current frequency
        self.group = defaultdict(list)     # frequency → stack of vals
        self.max_freq = 0

    def push(self, val: int) -> None:
        self.freq[val] += 1
        f = self.freq[val]
        self.max_freq = max(self.max_freq, f)
        self.group[f].append(val)

    def pop(self) -> int:
        val = self.group[self.max_freq].pop()
        self.freq[val] -= 1
        if not self.group[self.max_freq]:
            self.max_freq -= 1
        return val
