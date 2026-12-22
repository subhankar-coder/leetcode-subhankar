from functools import lru_cache

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        # Top Down Approach

        # len1,len2 = len(text1), len(text2)
        # @lru_cache()
        # def dfs(i,j):
        #     if i==len1 or j==len2:
        #         return 0
        #     if text1[i] == text2[j]:
        #         return 1+dfs(i+1,j+1)
        #     else:
        #         return max(dfs(i+1,j) , dfs(i,j+1))
        # return dfs(0,0)

        # Bottom Up Approach

        len1,len2 = len(text1),len(text2)
        dp = [[0]*(len1+1) for _ in range(len2+1)]

        for i in range(1, len2+1):
            for j in range(1, len1+1):
                if text1[j-1] == text2[i-1]:
                    dp[i][j] = 1+ dp[i-1][j-1]
                else:
                    dp[i][j] = max(dp[i-1][j],dp[i][j-1])

        return dp[len2][len1]
 
if __name__ == '__main__':
    solution = Solution()
    print(solution.longestCommonSubsequence(text1 = "abcde", text2 = "ace" ))


"""
    text1 = abcde , text2 = ace

      0  a  b  c  d  e
   0  0  0  0  0  0  0   
   a  0  1  1  1  1  1
   c  0  1  1  2  2  2
   e  0  1  1  2  2  3
    
  if text1[j] == text2[i]
    1+ dp[i-1][j-1]
  else:
     max(dp[i-1][j],dp[i][j-1])

"""
