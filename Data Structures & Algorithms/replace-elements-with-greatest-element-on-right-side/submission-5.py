class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        nextG = -1

        for i in range(len(arr) - 1, -1, -1):
            tmp = arr[i]
            arr[i] = nextG
            nextG = max(nextG, tmp)

        return arr    

