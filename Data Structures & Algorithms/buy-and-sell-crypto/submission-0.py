class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) == 1:
            return 0
        max_profit = 0
        gain = 0
        for i in range (len(prices)-1):
            gain += (prices[i+1]-prices[i])
            if(gain<0):
                gain = 0
            elif (gain > max_profit):
                max_profit = gain
        
        return max_profit