from functools import lru_cache
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        #Top Down Approach
        # len1,len2 = len(word1),len(word2)
        # @lru_cache()
        # def dfs(i,j) -> int:
        #     if i == len1:
        #         return len2-j
        #     if j == len2:
        #         return len1-i
        #     if word1[i]!=word2[j]:
        #         return 1+ min(dfs(i+1,j),dfs(i,j+1))
        #     else:
        #         return dfs(i+1,j+1)
        # return dfs(0,0)

        #Bottom Up Approach
        len1,len2 = len(word1),len(word2)
        dp = [[0]*(len2+1) for _ in range(len1+1)]
        for i in range(1,len1+1):
            dp[i][0]=i
        for j in range(1,len2+1):
            dp[0][j]=j

        for i in range(1,len1+1):
            for j in range(1,len2+1):
                dp[i][j] = dp[i-1][j-1] if word1[i-1]==word2[j-1] else 1+min(dp[i-1][j],dp[i][j-1])

        return dp[len1][len2]

if __name__ == "__main__":
    solution = Solution()
    print(solution.minDistance(word1 = "sea", word2 = "eat"))


"""
    # Top Down Approach
    
    word1 = sea, word2 = eat

            dfs(0,0) 1+min(1,3) -> 2
            word1[0] != word2[0]
            /                       \
    dfs(1,0)->1                  dfs(0,1) 3
  word1[1] == word2[0]          word[0] != word[1]     
     |                                /              \
  dfs(2,1) -> return 1          dfs(1,1) ->2         dfs(1,2) -> 3
  word1[2] == word2[1]        word1[1]!=word2[1]    word1[1] != word2[2]
     |                             /     \               /        \    
  dfs(3,2)                   dfs(1,2)->3  dfs(2,1)    dfs(2,2)->2  dfs(1,3)
    return 3-2 = 1            /    \       return 1    /     \       return 2
                           dfs(2,2) dfs(1,3)         dfs(2,3) dfs(3,2)
                        return 2    return 2         return 1  return 1


    # Bottom Up Approach
    
   
     0  s  e  a
   0 0  1  2  3
   e 1  2  1  2
   a 2  3  2  1
   t 3  4  3  2

   if word1[i] == word2[j]:
       dp[i][j] = dp[i-1][j-1]
    else:
        dp[i][j] = 1+ min(dp[i-1][j],dp[i][j-1])
    
"""