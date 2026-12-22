"""
32. Longest Valid Parentheses
Difficulty: Hard
https://leetcode.com/problems/longest-valid-parentheses/

──────────────────────────────────────────────────

Given a string containing just the characters '(' and ')', return the
length of the longest valid (well-formed) parentheses substring.



Example 1:

Input: s = "(()"
Output: 2
Explanation: The longest valid parentheses substring is "()".

Example 2:

Input: s = ")()())"
Output: 4
Explanation: The longest valid parentheses substring is "()()".

Example 3:

Input: s = ""
Output: 0



Constraints:

	• 0 <= s.length <= 3 * 10^4

	• s[i] is '(', or ')'.
"""
from functools import cache

class Solution:
    def longestValidParentheses(self, s: str) -> int:
        n=len(s)
        # @cache
        # def dfs(i):
        # 	if i<=0 or s[i]=="(":
        # 		return 0
        # 	if s[i-1]=="(":
        # 		return 2+dfs(i-2)
        # 	inner = dfs(i-1)
        # 	prev = i-inner-1
        # 	if prev >=0 and s[prev]=="(":
        # 		return inner+2+dfs(prev-1)
        # 	return 0
        # return max((dfs(i) for i in range(n)),default=0)

        # 1D Dp
        dp=[0]*n
        best=0
        for i in range(1,n):
        	if s[i] == ")":
        		if s[i-1]=="(":
        			dp[i]=2+(dp[i-2] if i>=2 else 0)
        		else:
        			prev = i-dp[i-1]-1
        			if prev >=0 and s[prev]=="(":
        				dp[i]=2+dp[i-1]+(dp[prev-1] if prev >=1 else 0)
        		best = max(best,dp[i])
        return best

if __name__ == "__main__":
	solution = Solution()
	print(solution.longestValidParentheses("()(())"))
"""
			(()

"""
