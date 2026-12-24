class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP, minB = 0, prices[0]

        for p in prices:
            minB = min(minB, p)
            maxP = max(maxP, p - minB)

        return maxP