class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        expected = sorted(heights)
        print(heights)
        print(expected)
        counter = 0

        for h, e in zip(heights, expected):
            if e != h:
                counter += 1

        return counter        



        