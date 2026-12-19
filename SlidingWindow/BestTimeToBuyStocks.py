class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)

        if n == 0: return 0
        l = 0
        r = 1

        p = 0
        while r < n:
            p = max(p, prices[r] - prices[l])
            if prices[r] < prices[l]:
                l = r
            r += 1

        return p
