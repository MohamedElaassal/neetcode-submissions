class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:


       left = 0
       s = sum(arr[:k-1])
       counter = 0
       for right in range(k-1, len(arr)):
            s += arr[right]
            avg = s / k
            if avg >= threshold:
                counter += 1

            if (right - left + 1) >= k:
                s -= arr[left]
                left += 1  

       return counter         
