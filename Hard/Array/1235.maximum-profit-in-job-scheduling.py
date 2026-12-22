"""
1235. Maximum Profit in Job Scheduling
Difficulty: Hard
https://leetcode.com/problems/maximum-profit-in-job-scheduling/

──────────────────────────────────────────────────

We have n jobs, where every job is scheduled to be done from
startTime[i] to endTime[i], obtaining a profit of profit[i].

You're given the startTime, endTime and profit arrays, return the
maximum profit you can take such that there are no two jobs in the
subset with overlapping time range.

If you choose a job that ends at time X you will be able to start
another job that starts at time X.



Example 1:

Input: startTime = [1,2,3,3], endTime = [3,4,5,6], profit =
[50,10,40,70]
Output: 120
Explanation: The subset chosen is the first and fourth job.
Time range [1-3]+[3-6] , we get profit of 120 = 50 + 70.

Example 2:



Input: startTime = [1,2,3,4,6], endTime = [3,5,10,6,9], profit =
[20,20,100,70,60]
Output: 150
Explanation: The subset chosen is the first, fourth and fifth job.
Profit obtained 150 = 20 + 70 + 60.

Example 3:

Input: startTime = [1,1,1], endTime = [2,3,4], profit = [5,6,4]
Output: 6



Constraints:

• 1 <= startTime.length == endTime.length == profit.length <= 5 *
10^4

        • 1 <= startTime[i] < endTime[i] <= 10^9

        • 1 <= profit[i] <= 10^4
"""

from bisect import bisect_left, bisect_right
from functools import cache


class Solution:
    def jobScheduling(
        self, startTime: list[int], endTime: list[int], profit: list[int]
    ) -> int:
        n = len(startTime)

        # Recursion bases solution with memorization
        #
        # jobs = sorted(zip(startTime, endTime, profit))
        # starts = [job[0] for job in jobs]
        # @cache
        # def dfs(i):
        #     if i >= n:
        #         return 0
        #     next_idx = bisect_left(starts, jobs[i][1])
        #     # print(i,next_idx)
        #     return max(dfs(i + 1), jobs[i][2] + dfs(next_idx))

        # return dfs(0)
        #
        # 1D Dp knapsack solution
        #
        #
        jobs = sorted(zip(startTime, endTime, profit), key=lambda x: x[1])
        ends = [j[1] for j in jobs]
        dp = [0] * (n + 1)
        for i in range(n):
            next_idx = bisect_right(ends, jobs[i][0])
            dp[i + 1] = max(dp[i], jobs[i][2] + dp[next_idx])
        return dp[-1]


if __name__ == "__main__":
    solution = Solution()
    print(
        solution.jobScheduling(
            startTime=[1, 2, 3, 3], endTime=[3, 4, 5, 6], profit=[50, 10, 40, 70]
        )
    )

"""
		startTime = [1,2,3,3], endTime = [3,4,5,6], profit = [50,10,40,70]
		[(1,2,50),(2,4,10),(3,5,40),(3,6,70)]

		1. first sort it by array[0]
		2. for every i , do bisect_left to land on the next possible starting range.
		3. after that position try to see every element possible and do that until we reach end.

		give the max of the score collected.

"""
