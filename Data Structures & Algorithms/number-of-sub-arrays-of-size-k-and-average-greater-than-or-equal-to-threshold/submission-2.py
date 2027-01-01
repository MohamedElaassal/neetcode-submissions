class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        l = 0
        counter = 0
        curSum = sum(arr[:k - 1])
        print(curSum)

        for r in range(k - 1, len(arr)):
            curSum += arr[r]

            if curSum >= k * threshold:
                counter += 1

            curSum -= arr[l]
            l += 1

        return counter