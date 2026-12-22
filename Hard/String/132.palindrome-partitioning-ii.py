"""
132. Palindrome Partitioning II
Difficulty: Hard
https://leetcode.com/problems/palindrome-partitioning-ii/

──────────────────────────────────────────────────

Given a string s, partition s such that every substring of the
partition is a palindrome.

Return the minimum cuts needed for a palindrome partitioning of s.



Example 1:

Input: s = "aab"
Output: 1
Explanation: The palindrome partitioning ["aa","b"] could be produced
using 1 cut.

Example 2:

Input: s = "a"
Output: 0

Example 3:

Input: s = "ab"
Output: 1



Constraints:

        • 1 <= s.length <= 2000

        • s consists of lowercase English letters only.
"""

from functools import cache


class Solution:
    def minCut(self, s: str) -> int:
        #  n = len(s)
        #  dp = [[False] * n for _ in range(n)]
        #  for i in range(n - 1, -1, -1):
        #      dp[i][i] = True
        #      for j in range(i + 1, n):
        #          if s[i] == s[j]:
        #              dp[i][j] = dp[i + 1][j - 1] or i + 1 == j

        #  @cache
        #  def dfs(i):
        #      # if i == n:
        #      #     return -1 if dp[0][n-1] else 0

        #      # print(i,j)
        #      if dp[i][n - 1]:
        #          return 0
        #      res = float("inf")
        #      for k in range(i, n):
        #          if dp[i][k]:
        #              res = min(res, 1 + dfs(k + 1))
        #              # print(i,k,j,res)
        #      return res

        #  return dfs(0)

        #  1D Partition DP

        # #   cuts = [0]*n
        # #   for i in range(1,n):
        # #       if not dp[0][i]:
        # #           cuts[i]=min(1+cuts[j] for j in range(i) if dp[j+1][i])

        # #   return cuts[-1]

        # # Expand in the middle DP problem

        n = len(s)
        cuts = [i for i in range(n)]

        def expand(left, right):
            while left >= 0 and right < n and s[left] == s[right]:
                new_cut = 0 if left == 0 else 1 + cuts[left - 1]
                cuts[right] = min(cuts[right], new_cut)
                left -= 1
                right += 1

        for mid in range(n):
            expand(mid, mid)
            expand(mid, mid + 1)
        return cuts[-1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.minCut("abb"))


"""

	          "ab"
	          i=0,j=1
	          k = 0,1
	          
	k=0,dp[0][0]=True             k=1,dp[1][0]=False
	1+dfs(1,1)                    1+dfs(2,1)


	aab

	0 1 2

	0 0  
"""
