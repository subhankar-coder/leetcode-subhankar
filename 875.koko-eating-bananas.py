import math

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left,right = 1, max(piles)
        def time_to_finish_bananas_with_speed_k(k):
            return sum(math.ceil(pile/k) for pile in piles)

        while left < right:
            mid = (left+right)>>1
            if time_to_finish_bananas_with_speed_k(mid) > h:
                left = mid+1
            else:
                right=mid
        return right


if __name__ == '__main__':
    solution = Solution()
    print(solution.minEatingSpeed(piles = [30,11,23,4,20], h = 6))
