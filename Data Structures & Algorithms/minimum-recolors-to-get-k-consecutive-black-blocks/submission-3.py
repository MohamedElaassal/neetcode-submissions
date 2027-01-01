class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        #blocks = "WBBWWBBWBW", k = 7
                   

        l = 0
        counter , res = 0, k

        for r in range(len(blocks)):
            if blocks[r] == "W":
                counter += 1


            if (r - l + 1) >= k:
                res = min(res, counter)
                if blocks[l] == "W":
                    counter -= 1
                l += 1

        return res                 