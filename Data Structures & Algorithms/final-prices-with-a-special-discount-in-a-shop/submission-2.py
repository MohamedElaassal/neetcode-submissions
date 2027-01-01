class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        #brute force

        discounts = prices

        for i in range(len(prices)):
            for j in range(i + 1, len(prices)):
                if prices[j] <= prices[i]:
                    discounts[i] = discounts[i] - discounts[j]
                    break

        return discounts            





