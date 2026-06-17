"""
Course Schedule — LeetCode #207 (Medium)

Original baseline solution credit: Gregory Hogg (@gahogg)
Repository: https://github.com/gahogg/Leetcode-Solutions

This file contains two approaches: DFS (3-state coloring) and BFS (Kahn's algorithm).
"""

from typing import List
from collections import deque


# ==============================================================================
# Approach 1: DFS — Cycle Detection with 3-State Coloring (Gregory Hogg baseline)
# ==============================================================================
# Time:  O(V + E) — each node and edge visited exactly once
# Space: O(V + E) — adjacency list + recursion stack

class DFSCycleDetectionSolution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Build adjacency list: prereq -> list of courses it unlocks
        adjacency = [[] for _ in range(numCourses)]
        for course, prereq in prerequisites:
            adjacency[prereq].append(course)

        # Three states for cycle detection
        UNVISITED, VISITING, VISITED = 0, 1, 2
        state = [UNVISITED] * numCourses

        def dfs(node: int) -> bool:
            """Returns True if no cycle is reachable from this node."""
            state[node] = VISITING  # mark as part of the current DFS path
            for neighbor in adjacency[node]:
                if state[neighbor] == VISITING:
                    return False  # back edge found — cycle detected
                if state[neighbor] == UNVISITED and not dfs(neighbor):
                    return False  # cycle found deeper in the recursion
            state[node] = VISITED  # fully explored — safe
            return True

        # Launch DFS from every unvisited node (graph may be disconnected)
        for course in range(numCourses):
            if state[course] == UNVISITED and not dfs(course):
                return False
        return True


# ==============================================================================
# Approach 2: BFS — Topological Sort via Kahn's Algorithm
# ==============================================================================
# Time:  O(V + E) — each node enqueued/dequeued once, each edge used once
# Space: O(V + E) — adjacency list + in-degree array + queue

class BFSTopologicalSortSolution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Build adjacency list and compute in-degrees
        adjacency = [[] for _ in range(numCourses)]
        in_degree = [0] * numCourses

        for course, prereq in prerequisites:
            adjacency[prereq].append(course)
            in_degree[course] += 1  # one more prerequisite for this course

        # Seed the queue with all courses that have zero prerequisites
        queue = deque()
        for course in range(numCourses):
            if in_degree[course] == 0:
                queue.append(course)  # no prerequisites — immediately available

        processed = 0  # count of courses we can successfully complete
        while queue:
            current = queue.popleft()
            processed += 1  # this course is completable
            for neighbor in adjacency[current]:
                in_degree[neighbor] -= 1  # prerequisite satisfied
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)  # all prerequisites now met

        # If we processed every course, no cycle exists
        return processed == numCourses


# ==============================================================================
# LeetCode submission (uses the DFS approach — matches the Gregory Hogg baseline)
# ==============================================================================

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjacency = [[] for _ in range(numCourses)]
        for course, prereq in prerequisites:
            adjacency[prereq].append(course)

        UNVISITED, VISITING, VISITED = 0, 1, 2
        state = [UNVISITED] * numCourses

        def dfs(node):
            state[node] = VISITING
            for neighbor in adjacency[node]:
                if state[neighbor] == VISITING:
                    return False
                if state[neighbor] == UNVISITED and not dfs(neighbor):
                    return False
            state[node] = VISITED
            return True

        for course in range(numCourses):
            if state[course] == UNVISITED and not dfs(course):
                return False
        return True
