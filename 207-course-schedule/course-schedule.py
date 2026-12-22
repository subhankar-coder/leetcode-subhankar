from collections import deque,defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        indegree,adj = [0]*numCourses,defaultdict(list)

        for a,b in prerequisites:
            indegree[a]+=1
            adj[b].append(a)

        dq=deque(i for i in range(numCourses) if indegree[i]==0)
        count=0
        # print(adj,indegree)
        while dq:
            idx = dq.popleft()
            count+=1
            for ele in adj[idx]:
                indegree[ele]-=1
                if indegree[ele]==0:
                    dq.append(ele)
        # print(order)
        return count==numCourses


