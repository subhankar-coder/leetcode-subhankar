class Solution:
    def elementsSmallerThenEqsUsingStairCase(self, matrix: list[list[int]],mid,r,c) -> int:
        count = 0
        row,col = 0,c-1
        while row < r and col >=0:
            if matrix[row][col] <= mid:
                count+= col+1
                row+=1
            else:
                col -=1
        return count

    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        left,right = matrix[0][0],matrix[-1][-1]
        # print(left,right)
        while left < right:
            mid = (left+right)//2
            if self.elementsSmallerThenEqsUsingStairCase(matrix,mid,len(matrix),len(matrix[0])) <k:
                left = mid+1
            else:
                right = mid
        return right
    
                
          


if __name__ == "__main__":
  solution = Solution()
  print(solution.kthSmallest(matrix = [[1,5,9],[10,11,13],[12,13,15]], k = 8))




"""
  1  5  9
  10 11 13
  12 13 15

  left = 1, right = 15
  mid = 8

  

"""
