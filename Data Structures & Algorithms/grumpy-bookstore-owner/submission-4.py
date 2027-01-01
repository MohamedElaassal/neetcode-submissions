class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        left = 0
        satisfied = 0
        trick = 0
        maxx = 0
        for right in range(len(grumpy)):
            if grumpy[right] == 0:
                satisfied += customers[right]

            else:
                trick += customers[right]

            if (right - left + 1) > minutes:
                if grumpy[left]:
                    trick -= customers[left]
                left += 1
            maxx = max(maxx, trick)    
        print(satisfied, trick)
        return satisfied + maxx        



        