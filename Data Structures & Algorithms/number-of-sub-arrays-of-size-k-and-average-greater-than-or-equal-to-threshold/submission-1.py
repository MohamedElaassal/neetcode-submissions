class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:

        l = 0
        counter = 0
        for r in range(k - 1, len(arr)):
            s = sum(arr[l:r+1])
            if (s / k) >= threshold:
                counter += 1
            
            l += 1


        return counter