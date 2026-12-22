class Solution:
    def getMoneyAmount(self, n: int) -> int:

        # def dfs(i,j):
        #     if i>=j:
        #         return 0

        #     min_sum=float("inf")
        #     for k in range(i,j+1):
        #         min_sum = min(min_sum,k+max(dfs(i,k-1),dfs(k+1,j)))

        #     return min_sum

        # return dfs(1,n)
        #
        #
        # Bottom Up DP

        dp=[[0]*(n+1) for _ in range(n+1)]

        for i in range(1,n+1):
            for j in range(i,n+1):
                dp[i][j]=float("inf")

        # print(dp)

        for i in range(n,0,-1):
            dp[i][i]=0
            for j in range(i+1,n+1):
                for k in range((i+j)//2,j): # worst case always lies on the right side of the array as the right side has higher numbers
                    # hence choosing them will cost more so choosing a right half number will gurrentee to be the worst case bottleneck
                    # 
                    # print(i,k,j)
                    dp[i][j] = min(dp[i][j],k+max(dp[i][k-1],dp[k+1][j]))


        # print(dp)

        return dp[1][n]


if __name__ == "__main__":
    solution = Solution()
    print(solution.getMoneyAmount(3))





"""
            n=3
            k=1,2,3              
            
          k=1,return 3                    k=2                                          k=3
          1+[2,3]                         2+[1,1]+[3,3]                                3+[1,2]+1 = 4
         /       \                        return 2                                     /      \
     k=2        k=3                                                                 k=1       k=2
     2+[3,3]    3+[2,2]                                                             1+[2,2]   2+[1,1] 
     return 2   return 3                                                            return 0   return 0



     1 2 3
   1 0 1 2 
   2 i 0 2
   3 i i 0    

    dp[i][j] = min(dp[i][j],k+max(dp[i][k-1],dp[k+1][j]))



2 2 3
1 1 2
1 1 3
1 2 3
    
            
"""     
