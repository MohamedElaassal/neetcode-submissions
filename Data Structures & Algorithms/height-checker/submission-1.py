class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        expected = sorted(heights)

        counter = 0
        for h, e in zip(heights, expected):
            if h != e:
                counter += 1

        return counter        



        