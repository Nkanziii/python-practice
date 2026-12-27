class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        best = 0
        lowest = prices[0]
        
        for price in prices:
            profit = price - lowest
            if profit > best :
                best = profit
            if price < lowest:
                lowest = price
            
        return best           
