class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        nums.insert(0,1)
        nums.append(1)
        n=len(nums)
        
        # def dfs(i,j):
        #     if j-i <=1:
        #         return 0
        #     max_ele=float("-inf")
        #     for k in range(i+1,j):
        #         max_ele = max(max_ele , nums[i]*nums[k]*nums[j] + dfs(i,k)+dfs(k,j))
        #
        #     return max_ele
        #
        # return dfs(0,n-1)
        #
        
        dp=[[float("-inf")]*n for _ in range(n-1)]
        
        for i in range(n-2,-1,-1):
            dp[i][i+1]=0
            for j in range(i+1,n):
                for k in range(i+1,j):
                    dp[i][j] = max(dp[i][j], nums[i]*nums[j]*nums[k]+dp[i][k]+dp[k][j])
        
        # print(dp)
        return dp[0][n-1]



if __name__ == "__main__":
    solution = Solution()
    print(solution.maxCoins(nums = [3, 1, 5, 8]))

"""
    instead doing opertion / brusting the k first , we need to think k we will perform last


                [1,3,1,5,8,1]
                 dfs(0,5) nums[0]*nums[1]*nums[5]
                k = 1..4
                   k=1
                /       \
            dfs(0,1)    dfs(1,5)
            return 0    k=2,3,4  nums[1]*nums[5]*nums[2] 
                        k=2
                        /         \
                    dfs(1,2)    dfs(2,5) nums[2]*nums[5]*nums[3]
                    return 0    k=3,4
                                k=3
                                /      \
                             dfs(2,3)   dfs(3,5)
 
    think of the boundary i and j as the wall and we are selecting k to burst last
    based on our selection we are doint partition ( as k is not bursted). and coin+max(dfs(i,k),dfs(k,j))
    

""" 
