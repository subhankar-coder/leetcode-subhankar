"""
646. Maximum Length of Pair Chain
Difficulty: Medium
https://leetcode.com/problems/maximum-length-of-pair-chain/

──────────────────────────────────────────────────

You are given an array of n pairs pairs where pairs[i] = [lefti,
righti] and lefti < righti.

A pair p2 = [c, d] follows a pair p1 = [a, b] if b < c. A chain of
pairs can be formed in this fashion.

Return the length longest chain which can be formed.

You do not need to use up all the given intervals. You can select
pairs in any order.

 

Example 1:

Input: pairs = [[1,2],[2,3],[3,4]]
Output: 2
Explanation: The longest chain is [1,2] -> [3,4].

Example 2:

Input: pairs = [[1,2],[7,8],[4,5]]
Output: 3
Explanation: The longest chain is [1,2] -> [4,5] -> [7,8].

 

Constraints:

	• n == pairs.length

	• 1 <= n <= 1000

	• -1000 <= lefti < righti <= 1000
"""

class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        # pairs.sort(key=lambda x: x[0])
        # n=len(pairs)
        # dp=[1]*n
        # for i in range(1,n):
        # 	for j in range(i):
        # 		if pairs[i][0] > pairs[j][1]:
        # 			dp[i]=max(dp[i],1+dp[j])

        # return dp[-1]
        #
        # Greedy Algorithim
        #
        pairs.sort(key=lambda x: x[1])
        count,last=0,float("-inf")
        for left,right in pairs:
        	if left > last:
        		count+=1
        		last=right
        return count

if __name__ == "__main__":
	solution = Solution()
	print(solution.findLongestChain([[1,2],[2,3],[3,4]]))
