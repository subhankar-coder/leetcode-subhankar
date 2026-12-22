"""
730. Count Different Palindromic Subsequences
Difficulty: Hard
https://leetcode.com/problems/count-different-palindromic-subsequences/

──────────────────────────────────────────────────

Given a string s, return the number of different non-empty
palindromic subsequences in s. Since the answer may be very large,
return it modulo 10^9 + 7.

A subsequence of a string is obtained by deleting zero or more
characters from the string.

A sequence is palindromic if it is equal to the sequence reversed.

Two sequences a1, a2, ... and b1, b2, ... are different if there is
some i for which ai != bi.

 

Example 1:

Input: s = "bccb"
Output: 6
Explanation: The 6 different non-empty palindromic subsequences are
'b', 'c', 'bb', 'cc', 'bcb', 'bccb'.
Note that 'bcb' is counted only once, even though it occurs twice.

Example 2:

Input: s =
"abcdabcdabcdabcdabcdabcdabcdabcddcbadcbadcbadcbadcbadcbadcbadcba"
Output: 104860361
Explanation: There are 3104860382 different non-empty palindromic
subsequences, which is 104860361 modulo 10^9 + 7.

 

Constraints:

	• 1 <= s.length <= 1000

	• s[i] is either 'a', 'b', 'c', or 'd'.
"""
from functools import cache
class Solution:
    def countPalindromicSubsequences(self, s: str) -> int:
    	n=len(s)
    	MOD = 10**9+7
    	# @cache
    	# def dfs(i,j):
    	# 	if i==j:
    	# 		return 1
    	# 	if i>j:
    	# 		return 0
    	# 	if s[i]!=s[j]:
    	# 		res= dfs(i+1,j)+dfs(i,j-1)-dfs(i+1,j-1)
    	# 	else:
    	# 		low,high = i+1,j-1
    	# 		while low < n and s[low]!=s[i]:
    	# 			low+=1
    	# 		while high >=0 and s[high]!=s[j]:
    	# 			high-=1
    	# 		if low > high:
    	# 			res= 2*dfs(i+1,j-1)+2
    	# 		elif low==high:
    	# 			res= 2*dfs(i+1,j-1)+1
    	# 		else:
    	# 			res= 2*dfs(i+1,j-1)-dfs(low+1,high-1)
    	# 	return res%MOD
    	# return dfs(0,n-1)
    	#
    	dp = [[0]*n for _ in range(n)]
    	for i in range(n-1,-1,-1):
    		dp[i][i]=1
    		for j in range(i+1,n):
    			if s[i]!=s[j]:
    				dp[i][j] = (dp[i+1][j]+dp[i][j-1] - dp[i+1][j-1])%MOD
    			else:
    				low,high = i+1,j-1
    				while low < n and s[low]!=s[i]:
    					low+=1
    				while high >=0 and s[high]!=s[j]:
    					high-=1
    				if low > high:
    					dp[i][j] = (2*dp[i+1][j-1]+2) % MOD
    				elif low == high:
    					dp[i][j] = (2*dp[i+1][j-1]+1)%MOD
    				else:
    					dp[i][j] = (2*dp[i+1][j-1] - dp[low+1][high-1] ) %MOD

    	return dp[0][n-1]
if __name__ == "__main__":
	solution = Solution()
	print(solution.countPalindromicSubsequences("bccb"))


"""
		bccb

		1. if s[i]!=s[j] then inside the number of palindrome possible is dfs(i,j-1)+dfs(i,j+1) but we have to remove
		all the overlaps where s[i] and s[j] are both considered at once as no outer palindrome can use both s[i] and s[j]
		,by inclusioin and exclusion principle.

		  
		2. if s[i] == s[j] , then the total number of possible palindromes are 2*dfs(i+1,j-1) because the inner palindromes
		gets one more outer wrapper of s[i] and s[j] and becomes palindrome.

		now to cope up with duplicates, we need to serach the lowest and the height position s[i]/s[j] is avaiable starting from
		i+1 ++, and j-1 --

		lets say the position found from left is low and from right is high.

	   i) if low > high , then no element is in between s[i+1,j-1] == s[i], so from the outer wrapper there are two possible sub-
		sequence which can be palindrome.

		"aba" -> s[i]=a & s[j]=a, and b!= s[i]!=s[j], hence the outer shell can have two more palindrome aa, a
		so, 2*dfs(i+1,j-1)+2

	   ii) low == high, there is one element so now in the outer wrapper only one possible subsequence.
		"aaa" -> s[i]=a & s[j]=a, and a = s[i] = s[j], hence outer shell can only have one palindrome aa and a is already taken
		care as a part of s[i+1,j-1].

	   iii) low < high, there are elements in between low,high for which the palindrome has already been counted for the wrapper
	   i and j.
	   so, total count is 2*dfs(i+1,j-1) - dfs(low+1,high-1)
		
"""
