from collections import deque

class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        n=len(graph)
        colors = [-1]*n
        dq=deque()
        for i in range(n):
            if colors[i]!=-1:
                continue
            dq.append(i)
            colors[i]=0
            while dq:
                u = dq.popleft()
                for v in graph[u]:
                    if colors[v]==-1:
                        colors[v]=1-colors[u]
                        dq.append(v)
                    elif colors[v]==colors[u]:
                        return False
        return True
