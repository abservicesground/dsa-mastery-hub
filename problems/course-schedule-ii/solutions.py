# ============================================================
# Problem: Course Schedule II (LeetCode #210)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import deque, defaultdict

# --- Approach 1: BFS (Kahn's Algorithm) ---
# Time: O(V + E) | Space: O(V + E)
class KahnSolution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        graph = defaultdict(list)
        in_degree = [0] * numCourses

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            in_degree[course] += 1

        # Start with courses that have no prerequisites
        queue = deque(i for i in range(numCourses) if in_degree[i] == 0)
        order = []

        while queue:
            course = queue.popleft()
            order.append(course)
            for neighbor in graph[course]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)

        return order if len(order) == numCourses else []


# --- Approach 2: DFS (Topological Sort) ---
# Time: O(V + E) | Space: O(V + E)
class DFSSolution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        graph = defaultdict(list)
        for course, prereq in prerequisites:
            graph[prereq].append(course)

        # States: 0 = unvisited, 1 = in progress, 2 = completed
        state = [0] * numCourses
        order = []
        has_cycle = [False]

        def dfs(course):
            if has_cycle[0]:
                return
            state[course] = 1  # Mark as in progress
            for neighbor in graph[course]:
                if state[neighbor] == 1:  # Cycle detected
                    has_cycle[0] = True
                    return
                if state[neighbor] == 0:
                    dfs(neighbor)
            state[course] = 2  # Mark as completed
            order.append(course)

        for i in range(numCourses):
            if state[i] == 0:
                dfs(i)

        if has_cycle[0]:
            return []
        return order[::-1]  # Reverse post-order = topological order


# --- LeetCode Submission ---
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        graph = defaultdict(list)
        in_degree = [0] * numCourses
        for c, p in prerequisites:
            graph[p].append(c)
            in_degree[c] += 1
        queue = deque(i for i in range(numCourses) if in_degree[i] == 0)
        order = []
        while queue:
            course = queue.popleft()
            order.append(course)
            for nei in graph[course]:
                in_degree[nei] -= 1
                if in_degree[nei] == 0:
                    queue.append(nei)
        return order if len(order) == numCourses else []
