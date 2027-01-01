class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        left, right = 0, len(nums) - 1
        arr = []
        for i, v in enumerate(nums):
            arr.append([i, v])
        print(arr) 
        sorted_arr = sorted(arr, key=lambda item: item[1])
        print(sorted_arr)

        while left <= right:
            if sorted_arr[left][1] + sorted_arr[right][1] == target:
                if sorted_arr[left][0] > sorted_arr[right][0]:
                    return [sorted_arr[right][0], sorted_arr[left][0]]
                else:    
                    return [sorted_arr[left][0], sorted_arr[right][0]]
            elif sorted_arr[left][1] + sorted_arr[right][1] > target:
                right -= 1
            else:
                left += 1
        
        return []               