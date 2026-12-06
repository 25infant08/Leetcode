from typing import List
from collections import defaultdict
class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)
        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1
        start = pairs[0][0]
        for node in graph:
            if outdegree[node] == indegree[node] + 1:
                start = node
                break
        path = []
        stack = [start]
        while stack:
            node = stack[-1]
            if graph[node]:
                nxt = graph[node].pop()
                stack.append(nxt)
            else:
                path.append(stack.pop())
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]