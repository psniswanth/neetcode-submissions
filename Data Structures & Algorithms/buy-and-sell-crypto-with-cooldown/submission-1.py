from functools import cache

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        holding = False

        @cache
        def solve(i,holding):
            if (i>=len(prices)):
                return 0

            if (holding):
                sell = prices[i] + solve(i+2,False)
                hold = solve(i+1,True)

                return max(sell,hold)
            else:
                buy = -prices[i] + solve(i+1,True)
                hold = solve(i+1,False)

                return max(buy,hold)


        return solve(0,holding)