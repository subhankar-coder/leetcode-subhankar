"""
546. Remove Boxes
Difficulty: Hard
https://leetcode.com/problems/remove-boxes/

──────────────────────────────────────────────────

You are given several boxes with different colors represented by
different positive numbers.

You may experience several rounds to remove boxes until there is no
box left. Each time you can choose some continuous boxes with the same
color (i.e., composed of k boxes, k >= 1), remove them and get k * k
points.

Return the maximum points you can get.



Example 1:

Input: boxes = [1,3,2,2,2,3,4,3,1]
Output: 23
Explanation:
[1, 3, 2, 2, 2, 3, 4, 3, 1]
----> [1, 3, 3, 4, 3, 1] (3*3=9 points)
----> [1, 3, 3, 3, 1] (1*1=1 points)
----> [1, 1] (3*3=9 points)
----> [] (2*2=4 points)

Example 2:

Input: boxes = [1,1,1]
Output: 9

Example 3:

Input: boxes = [1]
Output: 1



Constraints:

        • 1 <= boxes.length <= 100

        • 1 <= boxes[i] <= 100
"""

from functools import cache


class Solution:
    def removeBoxes(self, boxes: list[int]) -> int:
        n = len(boxes)
        # @cache
        # def dfs(i,j,k):
        # 	if i > j: return 0
        # 	res = (k+1)**2+dfs(i+1,j,0)
        #
        # 	for m in range(i+1,j+1):
        # 		if boxes[i]==boxes[m]:
        # 			res = max(res, dfs(i+1,m-1,0)+dfs(m,j,k+1))
        #
        # 	return res
        #
        # return dfs(0,n-1,0)
        #
        dp = [[[0] * n for _ in range(n)] for _ in range(n)]
        for i in range(n - 1, -1, -1):
            # This is a base case when i==j, so a single element is left and we are trying to see all possible k for that i
            # like lets say in my pocket i have k ele as the same color of boxes[i], so if i pop i then i will gain (k+1)**2 credit
            for k in range(i + 1):
                dp[i][i][k] = (k + 1) ** 2
            for j in range(i + 1, n):
                for k in range(i + 1):
                    # here we are trying to get all possible k that is having same color as boxes[i] so the upper limit is i
                    # considering all the elements from 0..i we are trying to see what could be the credit if we pop the i th ele
                    # which is having k occurances already in between 0..i
                    #
                    # Now a question came in my mind we can have such k that is not even possible means can be k no of same color ele not
                    # present there in the range 0..i which we are computing , but in line 85 we are only picking for dp[m][j][k+1] for
                    # only boxes[i]==boxes[m], so the impossible ks will automatically gets removed.
                    #
                    # We are only checking all the possible range and in that range all possible k , then using those pre computed values
                    # to check the in between [m...j] with k+1 boxes carried over.
                    res = (k + 1) ** 2 + dp[i + 1][j][0]
                    for m in range(i + 1, j + 1):
                        if boxes[i] == boxes[m]:
                            res = max(res, dp[i + 1][m - 1][0] + dp[m][j][k + 1])
                    dp[i][j][k] = res
        return dp[0][n - 1][0]


if __name__ == "__main__":
    solution = Solution()
    print(solution.removeBoxes([1, 3, 2, 2, 2, 3, 4, 3, 1]))


"""

	1,3,2,2,2,3,4,3,1

	so the logic is as bellow:

1.here we can not split the array and pick an elemet and its group lets say mth position of
	starting and m+k th position ending and then merge (i..m), (m+k..j) cause similar to burst ballon
    problem we can non create a wall at m or m+k cause there are possibility of these two halves to again,
	have consequtive elements and get merged into producing max result.
2. will take the same approach as burst ballons where we will choose a color at ith position now we have two options
   at any instance take the profit by poping the color and get (k+1)^2 profit or find the matching color and aggregate them
   while merging the colors in between [i..m] and move further with increasing k count by one.

3. so,res = (k+1)^2+dfs(i+1,j,0) , max(res,dfs(i+1,m-1,0)+dfs(m,j,k+1).

	
"""
