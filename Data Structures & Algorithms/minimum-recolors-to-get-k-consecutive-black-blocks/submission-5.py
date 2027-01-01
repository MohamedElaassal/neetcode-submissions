class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:

        left = 0
        counter = 0
        res = k
        for right in range(len(blocks)):
            if blocks[right] == "W":
                counter += 1

            if right - left + 1 >= k:
                res = min(res, counter)
                if blocks[left] == "W":
                    counter -= 1
                left += 1

        return res        
                
