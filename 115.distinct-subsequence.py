class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        sLen,tLen=len(s),len(t)

        # def dfs(i,j):
        #     if j==tLen:
        #         return 1
        #     if i == sLen:
        #         return int(j==tLen)
        #     if s[i]!=t[j]:
        #         return dfs(i+1,j)
        #     else:
        #         return dfs(i+1,j+1) + dfs(i+1,j)
        # return dfs(0,0)
        # 

        dp = [[0]*(sLen+1) for _ in range(tLen+1)]
        for i in range(sLen+1):
            dp[0][i] = 1

        for i in range(1,tLen+1):
            for j in range(1,sLen+1):
                dp[i][j] = dp[i][j-1] if s[j-1]!=t[i-1] else dp[i-1][j-1]+dp[i][j-1]

        return dp[tLen][sLen]

if __name__ == "__main__":
    solution = Solution()
    print(solution.numDistinct(s = "babgbag", t = "bag"))



"""          0123456      012345
         s = rabbbit, t = rabbit
         dfs(0,0) -> 3
         s[0] == t[0]
            /          \ 
        dfs(1,1)->3      dfs(1,0) -> 0
            s[1]==t[1]     
        /               \
   dfs(2,2) ->3          dfs(2,1) -> 0 
            s[2]=t[2]        
   /                           \
dfs(3,3) ->2                dfs(3,2) -> 1
    s[3] = t[3]           /       \
   /             \      dfs(4,3)  dfs(4,2)
dfs(4,4)->1     dfs(4,3) -> 1
s[4]!=t[4]       /       \
    |          dfs(5,4)  dfs(5,3) 
 dfs(5,4) (1+0) ->1
 s[5] = t[4]
  /          \
dfs(6,5)      dfs(6,4)
s[6]=t[5]   s[6] != t[4]
return 1        return 0
              

          0 r a b b b i t
        0 1 1 1 1 1 1 1 1
        r 0 1 1 1 1 1 1 1
        a 0 0 1 1 1 1 1 1
        b 0 0 0 1 2 3 3 3
        b 0 0 0 0 1 3 3 3
        i 0 0 0 0 0 0 3 3
        t 0 0 0 0 0 0 0 3

        dp[i][j] = dp[i][j-1] if t[i]!=s[j] else dp[i-1][j-1]+dp[i][j-1]
"""