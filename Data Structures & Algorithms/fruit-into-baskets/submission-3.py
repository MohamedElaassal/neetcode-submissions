class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        hash_map = {}
        l = 0
        maxx = 0
        for r in range(len(fruits)):
            hash_map[fruits[r]] = hash_map.get(fruits[r], 0) + 1
            while l < len(fruits) and  len(hash_map) > 2:
                hash_map[fruits[l]] -= 1
                if hash_map[fruits[l]] == 0:
                    del hash_map[fruits[l]]
                l += 1
            maxx = max(maxx, r - l + 1)


        return maxx    


                