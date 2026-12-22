"""
983. Minimum Cost For Tickets
Difficulty: Medium
https://leetcode.com/problems/minimum-cost-for-tickets/

──────────────────────────────────────────────────

You have planned some train traveling one year in advance. The days
of the year in which you will travel are given as an integer array
days. Each day is an integer from 1 to 365.

Train tickets are sold in three different ways:

        • a 1-day pass is sold for costs[0] dollars,

        • a 7-day pass is sold for costs[1] dollars, and

        • a 30-day pass is sold for costs[2] dollars.

The passes allow that many days of consecutive travel.

• For example, if we get a 7-day pass on day 2, then we can travel
for 7 days: 2, 3, 4, 5, 6, 7, and 8.

Return the minimum number of dollars you need to travel every day in
the given list of days.



Example 1:

Input: days = [1,4,6,7,8,20], costs = [2,7,15]
Output: 11
Explanation: For example, here is one way to buy passes that lets you
travel your travel plan:
On day 1, you bought a 1-day pass for costs[0] = $2, which covered
day 1.
On day 3, you bought a 7-day pass for costs[1] = $7, which covered
days 3, 4, ..., 9.
On day 20, you bought a 1-day pass for costs[0] = $2, which covered
day 20.
In total, you spent $11 and covered all the days of your travel.

Example 2:

Input: days = [1,2,3,4,5,6,7,8,9,10,30,31], costs = [2,7,15]
Output: 17
Explanation: For example, here is one way to buy passes that lets you
travel your travel plan:
On day 1, you bought a 30-day pass for costs[2] = $15 which covered
days 1, 2, ..., 30.
On day 31, you bought a 1-day pass for costs[0] = $2 which covered
day 31.
In total, you spent $17 and covered all the days of your travel.



Constraints:

        • 1 <= days.length <= 365

        • 1 <= days[i] <= 365

        • days is in strictly increasing order.

        • costs.length == 3

        • 1 <= costs[i] <= 1000
"""

from bisect import bisect_left
from functools import cache


class Solution:
    def mincostTickets(self, days: list[int], costs: list[int]) -> int:
        # @cache
        # def dfs(rem_days):
        # 	if rem_days <=0:
        # 		return 0
        # 	if rem_days not in days:
        # 		return dfs(rem_days-1)
        # 	else:
        # 		return min(costs[0]+dfs(rem_days-1),costs[1]+dfs(rem_days-7),costs[2]+dfs(rem_days-30))

        # return dfs(days[-1])
        #
        # DFS using index as state
        #
        # n=len(days)
        # @cache
        # def dfs(i):
        # 	if i>=n:
        # 		return 0
        # 	res = float("inf")
        # 	for j,cost in zip([1,7,30],costs):
        # 		next_i = bisect_left(days,days[i]+j)
        # 		res = min(res,cost+dfs(next_i))
        # 	return res
        # return dfs(0)
        #
        # 1D DP solution
        #
        dp = [float("inf")] * (days[-1] + 1)
        dp[0] = 0
        for i in range(1, days[-1] + 1):
            if i not in days:
                dp[i] = dp[i - 1]
            else:
                prev_1, prev_2, prev_3 = (
                    costs[0] + (dp[i - 1] if i - 1 >= 0 else 0),
                    costs[1] + (dp[i - 7] if i - 7 >= 0 else 0),
                    costs[2] + (dp[i - 30] if i - 30 >= 0 else 0),
                )
                dp[i] = min(dp[i], prev_1, prev_2, prev_3)
        return dp[-1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.mincostTickets(days=[1, 4, 6, 7, 8, 20], costs=[7, 2, 15]))
