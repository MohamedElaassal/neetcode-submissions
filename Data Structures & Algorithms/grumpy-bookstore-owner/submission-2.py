class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        left = 0
        satisfied = 0
        g = 0
        maxx = 0

        for right in range (len(customers)):
            if grumpy[right] == 0:
                satisfied += customers[right]
            else:
                g += customers[right]

            if right - left + 1 > minutes:
                if grumpy[left] == 1:
                    g -= customers[left]
                left += 1        
            maxx = max(maxx, g)
        return satisfied + maxx        
        