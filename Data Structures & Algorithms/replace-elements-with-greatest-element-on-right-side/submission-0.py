class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        new = [0] * n

        for i in range(n):
            if i == n - 1:
                new[i] = -1
            else:    
                new[i] = max(arr[i+1:])
        
        return new