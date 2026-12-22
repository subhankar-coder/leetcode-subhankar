class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        n=len(graph)
        visited = [0]*n
        result=[]
        def dfs(i):
            if visited[i]!=0:
                return visited[i]==2
            visited[i]=1
            for neighbor in graph[i]:
                if not dfs(neighbor):
                    return False
            visited[i]=2
            return True
        for i in range(n):
            if dfs(i):
                result.append(i)
        # print(visited)
        return result
