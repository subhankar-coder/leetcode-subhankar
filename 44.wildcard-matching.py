class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        sLen,pLen=len(s),len(p)
        # def dfs(i,j):
        #     if j==pLen:
        #         return i == sLen
        #     if i==sLen:
        #         return all(p[k]=="*" for k in range(j,pLen))
        #     if p[j]=='*':
        #         return dfs(i+1,j) or dfs(i,j+1)
        #     else:
        #         return (s[i]==p[j] or p[j]=='?') and dfs(i+1,j+1)
        # return dfs(0,0)
        # 
        dp = [[False]*(sLen+1) for _ in range(pLen+1)]
        dp[0][0]=True
        for i in range(1,pLen+1):
            dp[i][0] = False if p[i-1] != '*' else dp[i-1][0]
        for i in range(1,pLen+1):
            for j in range(1,sLen+1):
                dp[i][j] = dp[i-1][j] or dp[i][j-1] if p[i-1]=='*' else (s[j-1]==p[i-1] or p[i-1]=='?') and dp[i-1][j-1]

        print(dp)
        return dp[pLen][sLen]
        

if __name__ == "__main__":
    solution = Solution()
    print(solution.isMatch(s = "cb", p = "?a"))



"""

      0  a  a
    0 T  F  F
    * T  T  T

    dp[i][j] = dp[i-1][j-1] if p[j]==s[i] or p[j]='?' else dp[i-1][j] or dp[i][j-1] 


    0  c  b 
  0 T  F  F 
  ? F  T  F
  a F  
  
"""