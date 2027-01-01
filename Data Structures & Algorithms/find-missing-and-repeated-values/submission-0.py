class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        arr = []
        res = [0] * 2
        

        for i in range(len(grid[0])):
            for j in range(len(grid)):
                arr.append(grid[i][j])

        arr.sort()
        num_set = set(arr)
        for i in range( len(arr) + 1):
            if i not in num_set:
                res[1] = i


        for i in range(1,len(arr)):
            if arr[i] == arr[i - 1]:
                res[0] = arr[i]   

        return res         