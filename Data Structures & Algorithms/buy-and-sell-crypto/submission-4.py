class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mini = prices[0]
        maxprofit = 0
        for i in range(1,len(prices)):
            if prices[i] > mini:
                maxprofit = max(maxprofit,prices[i]-mini)

            else:
                mini = prices[i]
        return maxprofit