class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        p = 0
        i = 0
        for j in range(i+1,len(prices)):
            if prices[i] < prices[j]:
                p = max(p,prices[j]-prices[i])
            else:
                i = j
        return p
