"""
552. Student Attendance Record II
Difficulty: Hard
https://leetcode.com/problems/student-attendance-record-ii/

──────────────────────────────────────────────────

An attendance record for a student can be represented as a string
where each character signifies whether the student was absent, late,
or present on that day. The record only contains the following three
characters:

        • 'A': Absent.

        • 'L': Late.

        • 'P': Present.

Any student is eligible for an attendance award if they meet both of
the following criteria:

        • The student was absent ('A') for strictly fewer than 2 days total.

        • The student was never late ('L') for 3 or more consecutive days.

Given an integer n, return the number of possible attendance records
of length n that make a student eligible for an attendance award. The
answer may be very large, so return it modulo 10^9 + 7.



Example 1:

Input: n = 2
Output: 8
Explanation: There are 8 records with length 2 that are eligible for
an award:
"PP", "AP", "PA", "LP", "PL", "AL", "LA", "LL"
Only "AA" is not eligible because there are 2 absences (there need to
be fewer than 2).

Example 2:

Input: n = 1
Output: 3

Example 3:

Input: n = 10101
Output: 183236316



Constraints:

        • 1 <= n <= 10^5
"""

from functools import cache


class Solution:
    def checkRecord(self, n: int) -> int:
        MOD = 10**9 + 7

        # @cache
        # def dfs(idx, a, l):
        #     if idx == n:
        #         return 1
        #     res = dfs(idx + 1, a, 0)
        #     if l < 2:
        #         res += dfs(idx + 1, a, l + 1)
        #     if a < 1:
        #         res += dfs(idx + 1, a + 1, 0)

        #     return res % MOD

        # return dfs(0, 0, 0)
        #
        # State Machine 3D DP
        #
        #
        # dp = [[[0] * 3 for _ in range(2)] for _ in range(n + 1)]
        # dp[0][0][0] = 1
        # for i in range(1, n + 1):
        #     dp[i][0][0] = sum(dp[i-1][0]) % MOD
        #     dp[i][0][1] = dp[i - 1][0][0]
        #     dp[i][0][2] = dp[i - 1][0][1]

        #     dp[i][1][0] = sum(map(sum,dp[i-1]))% MOD
        #     dp[i][1][1] = dp[i - 1][1][0]
        #     dp[i][1][2] = dp[i - 1][1][1]

        # return sum(map(sum,dp[n]))%MOD

        # State Machine 2D DP space optimized
        #
        #
        dp = [[0] * 3 for _ in range(2)]
        dp[0][0] = 1
        for i in range(n):
            prev_sum = sum(map(sum, dp)) % MOD
            prev_first_row_sum = sum(dp[0]) % MOD
            dp[0][2] = dp[0][1]
            dp[0][1] = dp[0][0]
            dp[0][0] = prev_first_row_sum

            dp[1][2] = dp[1][1]
            dp[1][1] = dp[1][0]
            dp[1][0] = prev_sum
        return sum(map(sum, dp)) % MOD


if __name__ == "__main__":
    solution = Solution()
    print(solution.checkRecord(n=10101))


"""
		  (P)
       ┌──┐
       ▼  │
     [0, 0] ──(L)──► [0, 1] ──(L)──► [0, 2]
       ▲   ▲           │               │
       │   └───(P)─────┘               │
       └──────────────(P)──────────────┘
         │             │               │
        (A)           (A)             (A)     <-- all 3 drop to [1,
        0]
         ▼             ▼               ▼
       ┌──┐
       ▼  │
     [1, 0] ──(L)──► [1, 1] ──(L)──► [1, 2]
       ▲   ▲           │               │
       │   └───(P)─────┘               │
       └──────────────(P)──────────────┘


 """
