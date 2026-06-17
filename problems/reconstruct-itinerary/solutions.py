# ============================================================
# Problem: Reconstruct Itinerary (LeetCode #332)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import defaultdict

# --- Approach 1: Hierholzer's Algorithm (Eulerian Path) ---
# Time: O(E log E) | Space: O(E)
class HierholzerSolution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        graph = defaultdict(list)
        # Sort in reverse so pop() gives lexicographically smallest
        for src, dst in sorted(tickets, reverse=True):
            graph[src].append(dst)

        route = []

        def dfs(airport):
            while graph[airport]:
                dfs(graph[airport].pop())
            route.append(airport)  # Post-order: add when stuck

        dfs("JFK")
        return route[::-1]


# --- LeetCode Submission ---
class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        graph = defaultdict(list)
        for src, dst in sorted(tickets, reverse=True):
            graph[src].append(dst)
        route = []
        def dfs(airport):
            while graph[airport]:
                dfs(graph[airport].pop())
            route.append(airport)
        dfs("JFK")
        return route[::-1]
