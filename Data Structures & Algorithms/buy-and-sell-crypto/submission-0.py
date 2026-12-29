class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        min_p = float('inf')

        max_prof = 0

        for i in range(len(prices)):

            min_p = min(min_p,prices[i])

            prof=prices[i]-min_p

            max_prof=max(prof,max_prof)

        return max_prof
        