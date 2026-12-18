class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        profit = 0
        n = len(prices)
        for i in range (1,n):
            curr_profit = prices[i]-min_price
            if curr_profit > profit:
                profit=curr_profit
            min_price = min(min_price,prices[i])
        return profit 