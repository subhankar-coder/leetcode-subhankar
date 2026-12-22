class Solution:
    def minScoreTriangulation(self, values: list[int]) -> int:
        n = len(values)
        # def dfs(i,j):
        #     if j-i <= 1:
        #         return 0
        #     if j - i == 2:
        #         return values[i]*values[i+1]*values[j]
        #
        #     min_value = float("inf")
        #     for k in range(i+1,j):
        #         min_value = min(min_value, values[i]*values[k]*values[j] + dfs(i,k)+dfs(k,j))
        #
        #     return min_value
        # return dfs(0,n-1)

        dp = [[float("inf")]*n for _ in range(n-1)]
        # for i in range(n-1):
        #     dp[i][i+1] = 0
        # print(dp)
        # for i in range(2,n):
        #     for j in range(0,n-i):
        #         # print(j,i+j)
        #         for k in range(j+1,j+i):
        #             print(j,i+j,k)
        #             dp[j][i+j] = min(dp[j][i+j],values[j]*values[k]*values[i+j] + dp[j][k]+dp[k][i+j])
        #
        # print(dp)

        for i in range(n-2,-1,-1):
            dp[i][i+1]=0
            for j in range(i+2,n):
                for k in range(i+1,j):
                    base_value = values[i]*values[j]*values[k]
                    dp[i][j] = min(dp[i][j], base_value+dp[i][k]+dp[k][j])
                    

        return dp[0][n-1]

        
if __name__ == "__main__":
    solution = Solution()
    print(solution.minScoreTriangulation([3,7,4,5]))



"""
                3,7,4,5
                dfs(0,3)
                k=1
                /          \
           105+dfs(0,1)     dfs(1,3) + 140 + 105 = 245 
               return 0     k = 2  
                            dfs(1,2) , dfs(2,3)

                

                3, 7, 4, 5 -> 144
         60+     dfs(0,3)
               /            \
        84+  dfs(0,2)       dfs(2,3) -> 0
            

            3 7 4 5
          3 - 0 84 
          7 - - 0 140 
          4 - - - 0

        triangle -> (3*7*4) = 84  
        triangle -> (7*4*5) = 140

        square -> (3,7,4,5)
        k = 1
        triangle(7,4,5)+ (3*7*5) = 245 = dp[i][k]+dp[k][j]+values(i,k,j)
        
        k=2
        triangle(3,7,4)+(3*4*5) = 144

""" 
