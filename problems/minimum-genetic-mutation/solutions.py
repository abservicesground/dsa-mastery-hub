# ============================================================
# Problem: Minimum Genetic Mutation (LeetCode #433)
# Original baseline solution credit: Gregory Hogg (@gahogg)
# https://github.com/gahogg/Leetcode-Solutions
# ============================================================

from collections import deque

class BFSSolution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        bank_set = set(bank)
        if endGene not in bank_set: return -1
        queue = deque([(startGene, 0)])
        visited = {startGene}
        while queue:
            gene, mutations = queue.popleft()
            for i in range(8):
                for c in 'ACGT':
                    next_gene = gene[:i] + c + gene[i+1:]
                    if next_gene == endGene: return mutations + 1
                    if next_gene in bank_set and next_gene not in visited:
                        visited.add(next_gene)
                        queue.append((next_gene, mutations + 1))
        return -1

class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        bank_set = set(bank)
        if endGene not in bank_set: return -1
        queue = deque([(startGene, 0)])
        visited = {startGene}
        while queue:
            gene, mutations = queue.popleft()
            for i in range(8):
                for c in 'ACGT':
                    next_gene = gene[:i] + c + gene[i+1:]
                    if next_gene == endGene: return mutations + 1
                    if next_gene in bank_set and next_gene not in visited:
                        visited.add(next_gene)
                        queue.append((next_gene, mutations + 1))
        return -1
