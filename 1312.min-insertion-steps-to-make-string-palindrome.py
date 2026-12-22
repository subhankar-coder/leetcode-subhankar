class Solution:
    def minInsertions(self, s: str) -> int:
        sLen = len(s)
        # def dfs(i,j):
        #     if i>=j:
        #         return 0
        #     if s[i]==s[j]:
        #        return dfs(i+1,j-1)
        #     else:
        #        return 1+min(dfs(i+1,j),dfs(i,j-1))
        # return dfs(0,sLen-1)

        # Bottom Up Appraoch 
        # dp = [[0]*sLen for _ in range(sLen)]
        # for i in range(sLen-1,-1,-1):
        #     for j in range(i+1,sLen):
        #         dp[i][j] = dp[i+1][j-1] if s[i]==s[j] else 1+min(dp[i][j-1],dp[i+1][j])
        # print(dp)
        # return dp[0][sLen-1]

        # Bottom Up with 1D dp
        dp = [0]*sLen

        for i in range(sLen-1,-1,-1):
            prev=0 # as we are moving from right to left for j, till we reach j our last row j-1 gets overwritten, so prev = temp = j before update which becomes j-1 for next j
            print(s[i])
            for j in range(i+1,sLen):
                temp=dp[j]
                dp[j] = prev if s[i]==s[j] else 1+min(dp[j-1],dp[j])
                prev=temp
                print(s[j],dp,prev)
        return dp[sLen-1]
if __name__ == "__main__":
    solution = Solution()
    print(solution.minInsertions(s ="mbadm"))


"""
s = mbadm

    dfs(0,4)
    s[0]==s[4]
        |
    1+dfs(1,3) -> 2
    s[1]!=s[3]
    /                        \
1+dfs(2,3)->1              1+dfs(1,2) -> 1
s[2]!=s[3]           word[1]!=word[2]
/        \                   /        \
dfs(3,3)  dfs(2,2)         dfs(2,2)   dfs(1,1)
retrun 0   retutn 0        return 0   return 0

i=4, j=i+n=5
i=3, j= 4
i=2, j= 3,4
i=1, j = 2,3,4
i=0, j = 1,2,3,4
     m b a d m
  m    1 2 3 2
  b      1 2 2 
  a        1 2
  d          1
  m  0 0 0 0 0 

  m , dp = [0,0,0,0,0]
  d, dp = [0,0,0,0,1], temp = 0, prev = 0, temp = j-1 
  a , dp = [0,0,0,1, ] temp = 0, prev =0  
           [0,0,0,1,1+min(1,0)=1]
  b, dp = [0,0,1,_,_] temp = 0, prev = 0
          [0,0,1,1,_] temp = 1, prev = 1  
          [0,0,1,1,2]
  m , dp = [0,1,_,_,_] temp = 0, prev = 0
      dp = [0,1,1,_,_] temp = 1, prev = 1  
      dp = [0,1,1,2,_] temp = 1, perv = 1
      dp = [0,1,1,2,1] as s[i]=s[j]

    
"""       