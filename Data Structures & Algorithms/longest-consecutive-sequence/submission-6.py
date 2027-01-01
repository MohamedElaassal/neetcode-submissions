class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        nums = [0,3,2,5,4,6,1,1]

        nums = [0,3,2,5,4,6,1]

        hash_map(3 2 5 4 6 1)

       
        """
        s = set(nums)
        if not nums: 
            return 0
        longest = 0
        length = 0

        print(sorted(nums))
        for num in s:
            if (num - 1) not in s:
                length = 1
                while (num + length) in s:
                    length += 1
                longest = max(longest, length)
        return longest      