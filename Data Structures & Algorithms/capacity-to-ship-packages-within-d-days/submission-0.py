class Solution:
  
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def canShip(mid):
            ships = 1
            capacity = mid
            for w in weights:
                if capacity - w < 0:
                    ships += 1
                    capacity = mid
                capacity -= w
            return ships <= days  

        left = max(weights)
        right=sum(weights)
        res = right
        while left <= right: 
            mid = (left + right) // 2
            if canShip(mid):
                res = min(res, mid)
                right = mid - 1
            else:
                left = mid + 1

        return res            


        