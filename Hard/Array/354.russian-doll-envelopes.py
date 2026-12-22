"""
354. Russian Doll Envelopes
Difficulty: Hard
https://leetcode.com/problems/russian-doll-envelopes/

──────────────────────────────────────────────────

You are given a 2D array of integers envelopes where envelopes[i] =
[wi, hi] represents the width and the height of an envelope.

One envelope can fit into another if and only if both the width and
height of one envelope are greater than the other envelope's width and
height.

Return the maximum number of envelopes you can Russian doll (i.e.,
put one inside the other).

Note: You cannot rotate an envelope.



Example 1:

Input: envelopes = [[5,4],[6,4],[6,7],[2,3]]
Output: 3
Explanation: The maximum number of envelopes you can Russian doll is
3 ([2,3] => [5,4] => [6,7]).

Example 2:

Input: envelopes = [[1,1],[1,1],[1,1]]
Output: 1



Constraints:

        • 1 <= envelopes.length <= 10^5

        • envelopes[i].length == 2

        • 1 <= wi, hi <= 10^5
"""

from bisect import bisect_left


class Solution:
    def maxEnvelopes(self, envelopes: list[list[int]]) -> int:
        envelopes.sort(key=lambda x: (x[0], -x[1]))
        # print(envelopes)
        n = len(envelopes)
        # dp = [1]*n
        # for i in range(1,n):
        # 	for j in range(i):
        # 		if envelopes[i][1] > envelopes[j][1] and envelopes[i][0] > envelopes[j][0]:
        # 			dp[i]=max(dp[i],dp[j]+1)
        # return max(dp)

        result = []
        for i in range(n):
            if not result or result[-1] < envelopes[i][1]:
                result.append(envelopes[i][1])
            else:
                next_idx = bisect_left(result, envelopes[i][1])
                result[next_idx] = envelopes[i][1]

        return len(result)


if __name__ == "__main__":
    solution = Solution()
    print(solution.maxEnvelopes(envelopes=[[4, 5], [4, 6], [6, 7], [2, 3], [1, 1]]))
