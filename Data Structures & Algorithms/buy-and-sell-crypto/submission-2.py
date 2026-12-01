class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices)==1:
            return 0
        left = 0
        right = 1
        maxP = 0
        while right<len(prices):
            if prices[left]<prices[right]:
                maxP = max(maxP, prices[right]-prices[left])
            else:
                left = right
            right += 1
        return maxP

# \7, \1, 5, 3, 6, 4
# len = 6

# left = 0
# right = 1
# maxP = 0