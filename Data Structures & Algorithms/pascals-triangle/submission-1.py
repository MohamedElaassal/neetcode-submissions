class Solution:
    def generate(self, numRows: int) -> List[List[int]]:

        triangle = [[1]]

        for i in range(numRows - 1):
            tmp = [0] + triangle[-1] + [0]
            row = []
            for j in range(len(triangle[-1]) + 1):
                row.append(tmp[j] + tmp[j + 1]) 
            triangle.append(row)     

        return triangle
        