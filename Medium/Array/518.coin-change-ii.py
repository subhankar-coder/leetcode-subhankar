"""
518. Coin Change II
Difficulty: Medium
https://leetcode.com/problems/coin-change-ii/

──────────────────────────────────────────────────

You are given an integer array coins representing coins of different
denominations and an integer amount representing a total amount of
money.

Return the number of combinations that make up that amount. If that
amount of money cannot be made up by any combination of the coins,
return 0.

You may assume that you have an infinite number of each kind of coin.

The final answer is guaranteed to fit into a signed 32-bit integer.

 

Example 1:

Input: amount = 5, coins = [1,2,5]
Output: 4
Explanation: there are four ways to make up the amount:
5=5
5=2+2+1
5=2+1+1+1
5=1+1+1+1+1

Example 2:

Input: amount = 3, coins = [2]
Output: 0
Explanation: the amount of 3 cannot be made up just with coins of 2.

Example 3:

Input: amount = 10, coins = [10]
Output: 1

 

Constraints:

	• 1 <= coins.length <= 300

	• 1 <= coins[i] <= 5000

	• All the values of coins are unique.

	• 0 <= amount <= 5000
"""
from functools import cache

class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
    	n=len(coins)
    	# @cache
    	# def dfs(i,rem_amount):
    	# 	if rem_amount==0:
    	# 		return 1
    	# 	if i==n:
    	# 		return 0
    	# 	res = dfs(i+1,rem_amount)
    	# 	if coins[i] <= rem_amount:
    	# 		res += dfs(i,rem_amount-coins[i])
    	# 	return res
			

    	# return dfs(0,amount)
    	#
    	# 2D DP Bottom Up
    	#
    	# 
    	# dp=[[0]*(amount+1) for _ in range(n+1)]
    	# dp[0][0]=1
    	# for i in range(1,n+1):
    	# 	for j in range(amount+1):
    	# 		dp[i][j] = dp[i-1][j] + ((dp[i][j-coins[i-1]]) if j >= coins[i-1] else 0)

    	# # print(dp)
    	# return dp[-1][-1]
    	#
    	# 1D DP Bottom Up
    	#
    	dp=[0]*(amount+1)
    	dp[0]=1
    	for coin in coins:
    		for j in range(coin,amount+1):
    			dp[j] += dp[j-coin]
    		# print(dp)
    	return dp[-1]


if __name__ == "__main__":
	solution = Solution()
	print(solution.change(amount = 5, coins = [1,2,5]))        

"""
		0 1 2 3 4 5
	  0 1 0 0 0 0 0
	  1 1 1 1 1 1 1
	  2 1 1 2 2 3 3
	  5 1 1 2 2 3 4

	  dp[i][j] = dp[i-1][j]+dp[i-1][j-nums[i-1]] if j >= nums[i-1] else 0
	
"""
