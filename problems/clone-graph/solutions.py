"""
Clone Graph — LeetCode #133 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: DFS with HashMap and BFS with HashMap.
"""

from collections import deque
from typing import Optional


# ==============================================================================
# Node class definition (provided by LeetCode)
# ==============================================================================

class Node:
    def __init__(self, val: int = 0, neighbors: Optional[list] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


# ==============================================================================
# Approach 1: DFS with HashMap
# ==============================================================================
# Time:  O(V + E) — each node visited once, each edge traversed once
# Space: O(V) — hashmap stores one clone per node, recursion stack up to V deep

class DFSSolution:
    def cloneGraph(self, node: 'Node') -> 'Node':
        if not node:
            return None

        old_to_new = {}  # maps each original node to its cloned copy

        def dfs(original: 'Node') -> 'Node':
            # If we already cloned this node, return the clone (handles cycles)
            if original in old_to_new:
                return old_to_new[original]

            clone = Node(original.val)        # create the deep-copy node
            old_to_new[original] = clone      # register BEFORE recursing to handle cycles

            for neighbor in original.neighbors:
                # Recursively clone each neighbor and wire it into this clone
                clone.neighbors.append(dfs(neighbor))

            return clone

        return dfs(node)


# ==============================================================================
# Approach 2: BFS with HashMap
# ==============================================================================
# Time:  O(V + E) — each node enqueued/dequeued once, each edge examined once
# Space: O(V) — hashmap stores one clone per node, queue holds at most V nodes

class BFSSolution:
    def cloneGraph(self, node: 'Node') -> 'Node':
        if not node:
            return None

        old_to_new = {node: Node(node.val)}  # clone the starting node immediately
        queue = deque([node])                # BFS frontier starts with the original

        while queue:
            current = queue.popleft()

            for neighbor in current.neighbors:
                if neighbor not in old_to_new:
                    # First time seeing this neighbor — clone it and enqueue
                    old_to_new[neighbor] = Node(neighbor.val)
                    queue.append(neighbor)
                # Wire the cloned neighbor into the cloned current node's neighbor list
                old_to_new[current].neighbors.append(old_to_new[neighbor])

        return old_to_new[node]


# ==============================================================================
# LeetCode submission (uses the DFS approach — cleanest for the judge)
# ==============================================================================

class Solution:
    def cloneGraph(self, node: 'Node') -> 'Node':
        if not node:
            return None

        old_to_new = {}

        def dfs(original):
            if original in old_to_new:
                return old_to_new[original]
            clone = Node(original.val)
            old_to_new[original] = clone
            for neighbor in original.neighbors:
                clone.neighbors.append(dfs(neighbor))
            return clone

        return dfs(node)
