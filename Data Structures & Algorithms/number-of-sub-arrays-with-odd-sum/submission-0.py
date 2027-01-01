class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        MOD = 10**9 + 7

        even = 1
        odd = 0
        prefixSum = 0
        res = 0

        for num in arr:
            prefixSum += num

            if prefixSum % 2 == 0:
                res += odd
                even += 1
            else:
                res += even
                odd += 1

        return res % MOD