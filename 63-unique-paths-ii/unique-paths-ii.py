from functools import cache
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m,n = len(obstacleGrid),len(obstacleGrid[0])
        # @cache
        # def dfs(i,j):
        #     if i==m-1 and j==n-1:
        #         return 1 if obstacleGrid[i][j]==0 else 0
        #     if i>=m or j >=n or obstacleGrid[i][j]==1:
        #         return 0
        #     return dfs(i+1,j)+dfs(i,j+1)
        # return dfs(0,0)

        #2D Dp Solution

        # dp=[[0]*n for _ in range(m)]
        # for i in range(n):
        #     if obstacleGrid[0][i]==1:
        #         break
        #     dp[0][i]=1
        # for i in range(m):
        #     if obstacleGrid[i][0]==1:
        #         break
        #     dp[i][0]=1

        # for i in range(1,m):
        #     for j in range(1,n):
        #         if obstacleGrid[i][j]==1:
        #             continue
        #         dp[i][j]=dp[i-1][j]+dp[i][j-1]
        # return dp[-1][-1]
        
        #1D DP solution
        
        dp=[0]*n
        for i in range(n):
          if obstacleGrid[0][i]==1:
            break
          dp[i]=1
        for i in range(1,m):
          for j in range(1,n):
            if obstacleGrid[i][j] == 0:
              dp[j]+=dp[j-1]
            else:
              dp[j]=0
        return dp[-1]
              
if __name__ == "__main__":
  solution = Solution()
  print(solution.uniquePathsWithObstacles(obstacleGrid = [[0,1],[0,0]]))

