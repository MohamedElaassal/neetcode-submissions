class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:

        left = 0
        right = k - 1
        res = 0

        while right < len(arr):
            if (sum(arr[left:right+1]) // k) >= threshold:
                res += 1

            left += 1
            right += 1
        return res
        