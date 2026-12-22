"""
1000. Minimum Cost to Merge Stones
Difficulty: Hard
https://leetcode.com/problems/minimum-cost-to-merge-stones/

──────────────────────────────────────────────────

There are n piles of stones arranged in a row. The i^th pile has
stones[i] stones.

A move consists of merging exactly k consecutive piles into one pile,
and the cost of this move is equal to the total number of stones in
these k piles.

Return the minimum cost to merge all piles of stones into one pile.
If it is impossible, return -1.



Example 1:

Input: stones = [3,2,4,1], k = 2
Output: 20
Explanation: We start with [3, 2, 4, 1].
We merge [3, 2] for a cost of 5, and we are left with [5, 4, 1].
We merge [4, 1] for a cost of 5, and we are left with [5, 5].
We merge [5, 5] for a cost of 10, and we are left with [10].
The total cost was 20, and this is the minimum possible.

Example 2:

Input: stones = [3,2,4,1], k = 3
Output: -1
Explanation: After any merge operation, there are 2 piles left, and
we can't merge anymore.  So the task is impossible.

Example 3:

Input: stones = [3,5,1,2,6], k = 3
Output: 25
Explanation: We start with [3, 5, 1, 2, 6].
We merge [5, 1, 2] for a cost of 8, and we are left with [3, 8, 6].
We merge [3, 8, 6] for a cost of 17, and we are left with [17].
The total cost was 25, and this is the minimum possible.



Constraints:

        • n == stones.length

        • 1 <= n <= 30

        • 1 <= stones[i] <= 100

        • 2 <= k <= 30
"""

from itertools import accumulate
from functools import cache


class Solution:
    def mergeStones(self, stones: list[int], k: int) -> int:
        n = len(stones)
        if (n - 1) % (k - 1) != 0:
            return -1

        prefix = list(accumulate(stones, initial=0))

        # @cache
        # def dfs(i, j):
        #     if j - i + 1 < k:
        #         return 0
        #     min_sum = float("inf")
        #     for m in range(i, j, k - 1):
        #         min_sum = min(min_sum, dfs(i, m) + dfs(m + 1, j))
        #     if (j - i) % (k - 1) == 0:
        #         min_sum += prefix[j + 1] - prefix[i]
        #     return min_sum

        # return dfs(0, n - 1)

        dp = [[float("inf")]*n for _ in range(n)]
        for i in range(n-1,-1,-1):
            dp[i][i]=0
            for j in range(i+1,n):
                for m in range(i,j,k-1):
                    # print(i,m,j)
                    dp[i][j] = min(dp[i][j],dp[i][m]+dp[m+1][j])
                dp[i][j] += prefix[j+1]-prefix[i] if (j-i)%(k-1)==0 else 0

        # print(dp)
        return dp[0][n-1]

if __name__ == "__main__":
    solution = Solution()
    print(solution.mergeStones([3, 5, 1, 2, 6], 3))



"""

        we are trying to merge the (i,j) range to minimum number of piles we can make out of this with minimum cost.
        if we see the number of piles less than k, then we can not combine them to one pile so will return 0.

        if there are n piles after merging it will become 1 so the total pile count reduce is n-1, after every move
        k piles are becoming 1 pile so number of reduce per step is k-1, hence we check (n-1)%(k-1)==0,which means
        can we eliminate (n-1) piles in (k-1) piles per step rate.

        second question why we are keeping the check (j-i)%(k-1) after the dfs.
        thats because even if j-i is not reducable to 1 , it can be reduced to some number and that can further be used
        with the right side reduced one to to reduce further.

        if (j-i) not reducable to 1 pile then will not count its cost but the reduction happens inside the range for the
        sub arrays that we need to count.

        so goal is not to reduce it to 1 pile but to reduce it to min number of piles with min cost.

        example , [3,5,1,2,6]

        i=0,j=4, m=0
        right subtree , [1,4]

        (4-1)%(3-1)=3%2 = 1 !=0, 3 piles with size of 2 redution can never be reduced to 1 pile.

        but i=2,j=4, m=1
        sub array [1,2,6] -> can be merged to one and the cost is 1+2+6 = 9
        so the two subarray is [5,9] , dfs(1,1) -> produces 5 as (1-1)%(k-1)=0, return prefix[i+1]-prefix[i]
    
"""
