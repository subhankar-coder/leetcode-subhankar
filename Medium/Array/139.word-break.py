"""
139. Word Break
Difficulty: Medium
https://leetcode.com/problems/word-break/

──────────────────────────────────────────────────

Given a string s and a dictionary of strings wordDict, return true if
s can be segmented into a space-separated sequence of one or more
dictionary words.

Note that the same word in the dictionary may be reused multiple
times in the segmentation.



Example 1:

Input: s = "leetcode", wordDict = ["leet","code"]
Output: true
Explanation: Return true because "leetcode" can be segmented as "leet
code".

Example 2:

Input: s = "applepenapple", wordDict = ["apple","pen"]
Output: true
Explanation: Return true because "applepenapple" can be segmented as
"apple pen apple".
Note that you are allowed to reuse a dictionary word.

Example 3:

Input: s = "catsandog", wordDict = ["cats","dog","sand","and","cat"]
Output: false



Constraints:

        • 1 <= s.length <= 300

        • 1 <= wordDict.length <= 1000

        • 1 <= wordDict[i].length <= 20

        • s and wordDict[i] consist of only lowercase English letters.

        • All the strings of wordDict are unique.
"""

from functools import cache


class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        n = len(s)

        # @cache
        # def dfs(i, j):
        #     if j == n - 1:
        #         # print(s[i:n])
        #         return s[i : j + 1] in wordDict

        #     if s[i : j + 1] not in wordDict:
        #         return dfs(i, j + 1)
        #     else:
        #         return dfs(j + 1, j + 1) or dfs(i, j + 1)

        # return dfs(0, 0)
        #
        # Bottom Up Solution 1D DP
        #
        #

        wordSet = set(wordDict)
        max_len = max(map(len,wordSet))
        dp=[False]*(n+1)
        dp[0]=True
        for i in range(1,n+1):
            for j in range(max(0,i-max_len),i):
                if dp[j] and s[j:i] in wordSet:
                    dp[i]=True
                    break

        return dp[-1]
                    
        


if __name__ == "__main__":
    solution = Solution()
    print(
        solution.wordBreak(
            s = "leetcode", wordDict = ["leet","code"]
        )
    )
"""
                applepenapple, ["apple","pen"]
                FFFFTFFTFFFFT 
"""
