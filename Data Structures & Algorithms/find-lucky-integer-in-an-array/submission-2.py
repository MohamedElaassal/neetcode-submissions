class Solution:
    def findLucky(self, arr: List[int]) -> int:
        lucky = -1

        freq = Counter(arr)
        print("freq : ", freq)
        
        {1:1,2:3,3:3}

        for i, v in freq.items():

            if i == v and i > lucky:
                lucky = i


        return lucky
        