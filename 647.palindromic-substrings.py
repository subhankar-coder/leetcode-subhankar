class Solution:
    def countSubstrings(self, s: str) -> int:
        # Top Down Approach

        # n=len(s)
        # def dfs(i,j):
        #     if i>=j:
        #         return True
        #     if s[i]!=s[j]:
        #         return False
        #     return dfs(i+1,j-1)

        # result = n
        # for i in range(n):
        #     for j in range(i+1,n):
        #         result+=dfs(i,j)

        # return result

        # Bottom Up Approach
        # n=len(s)
        # result=n
        # dp = [[False]*n for _ in range(n)]
        
        # for i in range(n-1,-1,-1):
        #     dp[i][i]=True
        #     for j in range(i+1,n):
        #         if s[i]==s[j]:
        #             dp[i][j]=dp[i+1][j-1] or j-i==1
        #             if dp[i][j]:
        #                 result+=1
        # return result

        #Bottom Up 1D Dp
        n=len(s)
        result = n
        dp =[False]*n
        for i in range(n-1,-1,-1):
            prev = False
            dp[i]=True
            for j in range(i+1,n):
                temp = dp[j]
                if s[i] == s[j]:
                    dp[j]=prev or j-i==1
                    if dp[j]: result+=1
                else:
                    dp[j]=False
                prev=temp
        return result





if __name__ == '__main__':
    solution = Solution()
    print(solution.countSubstrings("aaa"))

"""

"""
