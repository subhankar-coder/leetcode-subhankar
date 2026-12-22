from functools import cache
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # @cache
        # def dfs(row,col):
        #     if row==m-1 and col == n-1:
        #         return 1
        #     if row >=m or col >= n:
        #         return 0
        #     return dfs(row+1,col)+dfs(row,col+1)
        # return dfs(0,0)

        #2D DP solution

        # dp=[[0]*n for _ in range(m)]
        # for i in range(n):
        #     dp[0][i]=1
        # for i in range(m):
        #     dp[i][0]=1
        # for i in range(1,m):
        #     for j in range(1,n):
        #         dp[i][j]=dp[i-1][j]+dp[i][j-1]
        # return dp[-1][-1]

        #1D Dp Solution

        dp=[1]*n
        for i in range(1,m):
            for j in range(1,n):
                dp[j]+=dp[j-1]
        return dp[-1]

