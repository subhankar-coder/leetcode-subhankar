class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        m,n = len(nums1),len(nums2)
        if n < m:
            m,n = n,m
            nums1,nums2 = nums2,nums1
        left,right = 0,m
        while left <= right:
            i = (left+right)//2
            j = (m+n+1)//2 - i

            mLeft = float("-inf") if i<=0 else nums1[i-1]
            mRight = float("inf") if i == m else nums1[i]

            nLeft = float("-inf") if j<=0 else nums2[j-1]
            nRight = float("inf") if j==n else nums2[j]

            if mLeft <= nRight and nLeft <= mRight:
                return max(mLeft,nLeft) if (m+n)%2 ==1 else (max(mLeft,nLeft)+min(mRight,nRight))/2
            elif mLeft > nRight:
                right = i-1
            else:
                left = i+1

if __name__ == '__main__':
    solution = Solution()
    print(solution.findMedianSortedArrays(nums1 = [1,3], nums2 = [2]))
