class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows <=1:
            return s
        n = len(s)
        result,direction,currentRow = ["" for _ in range(numRows)],1,0
        for i in range(n):
            result[currentRow]=result[currentRow]+s[i]
            currentRow += direction
            if currentRow == 0:
                direction= 1
            elif currentRow== numRows-1:
                direction= -1

        return "".join(x for x in result)



if __name__ == '__main__':
    solution = Solution()
    print(solution.convert(s = "PAYPALISHIRING", numRows = 3))


"""
    PAYPALISHIRING



"""
