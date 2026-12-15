class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        profit = 0
        i = 0
        while i <= n-1:
            if i + 1 < n:
                while i + 1 < n and prices[i + 1] >= prices[i]:
                    profit += (prices[i + 1] - prices[i])
                    i += 1
            i += 1
        return profit
