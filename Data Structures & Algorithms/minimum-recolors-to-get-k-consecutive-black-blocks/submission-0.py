class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        left = 0
        recolors = 0
        minn = k

        for right in range(len(blocks)): 
            if blocks[right] == "W":
                recolors += 1

            if (right - left + 1) == k:
                minn = min(minn, recolors)
                if blocks[left] == "W":
                    recolors -= 1
                left += 1

        return minn                

            
        