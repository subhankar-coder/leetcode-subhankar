class Solution:
    def findKthNumber(self, m: int, n: int, k: int) -> int:
        def countElementsSmallerEqs(mid):
            return sum(min(mid//(x+1),n) for x in range(m))
                
        left , right = 1, m*n
        while left < right:
            mid = (left+right)//2
            if countElementsSmallerEqs(mid) < k:
                left = mid+1
            else:
                right = mid
        return right


if __name__ == "__main__":
    solution = Solution()
    print(solution.findKthNumber(m = 3, n = 3, k = 5))
    


"""
   3*3 -> matrix, k -> 5
   
   1 2 3
   2 4 6
   3 6 9
   
   how to find out how many elements are less than eqs to a particular numer?
   
   basically , r * c <= mid
   
    
"""