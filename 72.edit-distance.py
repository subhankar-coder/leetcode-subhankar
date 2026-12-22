class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        len1,len2 = len(word1),len(word2)
#         def dfs(i,j):
#             if i == len1:
#                 return len2-j
#             if j == len2:
#                 return len1-i
#                 
#             if word1[i]==word2[j]:
#                 return dfs(i+1,j+1)
#             else:
#                 return 1+ min(dfs(i+1,j+1),dfs(i+1,j),dfs(i,j+1))
# 
#         return dfs(0,0)
# 
        dp = [[0]*(len1+1) for _ in range(len2+1)]
        for i in range(1,len1+1):
            dp[0][i]=i
        for j in range(1,len2+1):
            dp[j][0]=j

        for i in range(1,len2+1):
            for j in range(1,len1+1):
                dp[i][j] = dp[i-1][j-1] if word1[j-1]==word2[i-1] else 1+min(dp[i-1][j-1], dp[i][j-1], dp[i-1][j])

        return dp[len2][len1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.minDistance(word1 = "horse", word2 = "ros"))


"""
horse, ros
        dfs(0,0) -> 3
        word1[0] != word2[0]
        /                 \        
 1+dfs(1,1) 1+2 = 3      1+dfs(1,0)  
rorse 
  |
word1[1] == word2[1]
  |
1+dfs(2,2) -> 1+1
word1[2]!=word2[2]
/              \
dfs(3,3)       dfs(3,2)
return 2       word1[3] == word2[2]
                  rose    
                   |
                  def(4,3)
                   return 1


   
     0 h o r s e
  0  0 1 2 3 4 5 
  r  1 1 2 2 3 4
  o  2 2 1 2 3 4
  s  3 3 2 2 2 3

  dp[i][j] = dp[i-1][j-1] if word1[i]==word2[j] else 1+min(dp[i-1][j-1],dp[i][j-1],dp[i-1][j])
  
"""     