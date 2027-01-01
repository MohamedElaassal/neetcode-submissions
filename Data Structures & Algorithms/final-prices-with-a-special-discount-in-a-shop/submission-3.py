class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:

        stack = []
        discounts = prices

        for i, v in enumerate(prices):
            while stack and prices[stack[-1]] >= v:
                idx = stack.pop()
                discounts[idx] = prices[idx] - v 

            stack.append(i)

        return discounts    






