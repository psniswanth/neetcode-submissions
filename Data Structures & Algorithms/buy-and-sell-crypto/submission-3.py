class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        def price(i,j):
            return prices[j] - prices[i]
            
        left = 0 
        

        max_profit = 0
        for right in range(1,len(prices)):
            
            if (prices[left]>prices[right]):
                left = right
            else:
                max_profit = max(max_profit,price(left,right))
                

        return max_profit


            