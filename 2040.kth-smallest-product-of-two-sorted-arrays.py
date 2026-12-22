from bisect import bisect_left, bisect_right

class Solution:
    def kthSmallestProduct(self, nums1: list[int], nums2: list[int], k: int) -> int:
        left,right = -10**10, 10**10
        def count_elements_smaller_than_eqs(mid):
          count = 0
          for ele in nums1:
            if ele ==0:
              count += len(nums2) if mid >=0 else 0
            elif ele > 0:
              count += bisect_right(nums2,mid/ele)
            else:
              count += len(nums2)-bisect_left(nums2,mid/ele)

          return count

        while left < right:
          mid = (left+right) >> 1
          if count_elements_smaller_than_eqs(mid) < k:
            left = mid+1
          else:
            right = mid

        return right

if __name__ == "__main__":
    solution = Solution()
    print(solution.kthSmallestProduct(nums1 = [-4,-2,0,3], nums2 = [2,4], k = 6))
    
    
"""

left=1, right = 2,k=6
mid1 = 1
mid2 = 6
2 | 4
-4 -2 0 3
"""
