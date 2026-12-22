class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        
        #Top Down Approach

        # n = len(s)
        # def dfs(i,j):
        #     if i > j:
        #         return 0
        #     if i == j:
        #         return 1
        #     if s[i]==s[j]:
        #         return 2+dfs(i+1,j-1)
        #     else:
        #         return max(dfs(i+1,j),dfs(i,j-1))
        #
        # return dfs(0,n-1)
        #
        
        #Bottom Up Approach


        # n=len(s)
        # dp=[[0]*n for _ in range(n)]
        #
        # for i in range(n-1,-1,-1):
        #     dp[i][i]=1
        #     for j in range(i+1,n):
        #         dp[i][j] = 2+dp[i+1][j-1] if s[i]==s[j] else max(dp[i][j-1],dp[i+1][j])
        #
        # return dp[0][n-1]
        
        #Bottom Up Approach 1d dp
        
        n=len(s)
        dp = [0]*n
        
        for i in range(n-1,-1,-1):
            prev = 0
            for j in range(i+1,n):
                temp = dp[j]
                if s[i]==s[j]:
                    dp[j] = 2+prev
                else:
                    dp[j] = max(dp[j],dp[j-1])
                prev=temp
        
        return dp[n-1]
if __name__ == "__main__":
    solution = Solution()
    print(solution.longestPalindromeSubseq("bbbab"))

"""
                              bbbab
                              dfs(0,4)
                              s[i] == s[j]
                                 |
                              2+dfs(1,3) 2+max(1,2) = 4
                              s[i] != s[j]   
                             /             \
                         dfs(2,3)->1        dfs(1,2) -> 2
                        s[i]!=s[j]          s[i]==s[j]
                        /       \           2+dfs(2,1) -> 0
                    dfs(3,3)    dfs(2,2)      
                    return 1    return 1


"""
