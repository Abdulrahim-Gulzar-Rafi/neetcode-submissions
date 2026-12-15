class NumMatrix:
    sums = list(list())
    def __init__(self, matrix: List[List[int]]):
        m, n = len(matrix), len(matrix[0])
        self.sums = []
        for i in range(m):
            sum = 0
            row_sum = []
            for j in range(n):
                sum += matrix[i][j]
                area_sum = sum
                if i-1 >= 0:
                    area_sum += self.sums[i-1][j]
                row_sum.append(area_sum)
                
            self.sums.append(row_sum)

        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        # remove all above
        sum = self.sums[row2][col2]
        if row1 > 0:
            removei = row1 -1
            sum -= self.sums[removei][col2]
        
        # remove all to the left
        if col1 > 0:
            removej = col1-1
            sum -= self.sums[row2][removej]

        # add the intersection of the removed
        if row1 > 0 and col1 > 0:
            sum += self.sums[row1-1][col1-1]
        
        return sum


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)