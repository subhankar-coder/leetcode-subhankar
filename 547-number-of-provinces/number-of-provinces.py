class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n=len(isConnected)
        visited = [False]*n
        def dfs(i):
            if not visited[i]:
                visited[i]=True
                for j in range(n):
                    if j!=i and isConnected[i][j]==1:
                        dfs(j)
        count=0
        for i in range(n):
            if not visited[i]:
                dfs(i)
                count+=1
        return count


if __name__ == '__main__':
    solution = Solution()
    print(solution.findCircleNum(isConnected = [[1,1,0],[1,1,0],[0,0,1]]))
