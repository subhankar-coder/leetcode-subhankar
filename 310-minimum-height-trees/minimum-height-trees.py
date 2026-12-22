from collections import deque

class Solution:
    def findMinHeightTrees(self, n: int, edges: list[list[int]]) -> list[int]:
        if n <=2:
            return list(range(n))
        remaining_element = n
        adj,indegree=[[] for _ in range(n)],[0]*n
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
            indegree[u]+=1
            indegree[v]+=1
        dq = deque(i for i in range(n) if indegree[i]==1)

        while remaining_element > 2:
            layer_size = len(dq)
            remaining_element-=layer_size
            for _ in range(layer_size):
                u = dq.popleft()
                for v in adj[u]:
                    indegree[v]-=1
                    if indegree[v]==1:
                        dq.append(v)
        return list(dq)


