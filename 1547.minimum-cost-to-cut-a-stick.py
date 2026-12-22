class Solution:
    def minCost(self, n: int, cuts: list[int]) -> int:
        cuts.sort()
        cuts.insert(0,0)
        cuts.append(n)
        # print(cuts)
        ln = len(cuts)
        # def dfs(i,j):
        #     if j-i <=1:
        #         return 0
        #     min_partition = float("inf")
        #     for k in range(i+1,j):
        #         min_partition = min(min_partition, (cuts[j]-cuts[i])+dfs(i,k)+dfs(k,j))
        #
        #     return min_partition
        #
        # return dfs(0,ln-1)
        #
        
        dp = [[float("inf")]*ln for _ in range(ln-1)]
        for i in range(ln-2,-1,-1):
            dp[i][i+1]=0
            for j in range(i+1,ln):
                for k in range(i+1,j):
                    # print(i,k,j)
                    dp[i][j] = min(dp[i][j] , (cuts[j]-cuts[i])+dp[i][k]+dp[k][j])

        # print(dp)
        return dp[0][ln-1]
    


if __name__ == "__main__":
    solution = Solution()
    print(solution.minCost(n = 7, cuts = [1,3,4,5]))
    

"""
                    [0,1,3,4,5,7]

                    7+  dfs(0,6)
                        k=1    
                        /       \
                    dfs(0,1)    dfs(1,6)
                    return 0    for k =2 
                                /         \
                              dfs(1,2)    dfs(2,6)


                like that we have to make every cuts in all possible order and have to calculate the cost
                the min cost path/order of cut is the answer




        0 1 2 3 4 5

       0
       1
       2     0 0 
       3       0 0 3     
       4         0 0 


       so like this for every k we have to calculate the min cut by seeing the i,k and k,j and 
       update dp[i][j]


"""
