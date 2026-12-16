class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        minprice = prices[0]
        for i in range(1,len(prices)):
            minprice = min(prices[i],minprice)
            profit = prices[i]-minprice
            maxprofit = max(maxprofit,profit)
        return maxprofit
