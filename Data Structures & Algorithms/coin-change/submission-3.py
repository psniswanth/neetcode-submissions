class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [amount+1]*(amount+1)
        dp[0] = 0

        for i in range(1,amount+1):
            t = []

            for c in coins:
                if (i-c)>=0 and dp[i-c]!=(amount+1):
                    t.append(dp[i-c])
                
            if t:
                dp[i] = 1 + min(t)
            
        if dp[amount]!=(amount+1):
            return dp[amount]
        else:
            return -1