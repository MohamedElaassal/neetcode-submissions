class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        l = []
        arr = sorted(nums)

        for i, target in enumerate(arr):
            if target > 0:
                break

            if i > 0 and target == arr[i - 1]:
                continue
            left = i + 1
            right = len(arr) - 1

            while left < right:
                s = target + arr[left] + arr[right]
                if s > 0:
                    right -= 1
                elif s < 0:
                    left += 1
                else:
                    l.append([target, arr[left], arr[right]])
                    left += 1
                    right -= 1
                    while left < right and arr[left] == arr[left - 1]:
                        left += 1

        return l