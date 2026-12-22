from collections import deque,defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        indegree,adj = [0]*numCourses,defaultdict(list)
        for a,b in prerequisites:
            indegree[a]+=1
            adj[b].append(a)
        ord=[]
        # print(adj)
        dq=deque(i for i in range(numCourses) if indegree[i]==0)
        while dq:
            idx = dq.popleft()
            ord.append(idx)
            for ele in adj[idx]:
                indegree[ele]-=1
                if indegree[ele]==0:
                    dq.append(ele)
        return ord if len(ord)==numCourses else []
