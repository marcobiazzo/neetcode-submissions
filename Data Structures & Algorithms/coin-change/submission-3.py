import math

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        # coinChange(coins, amount) minimumn number of coins needed to sum up to amount

        # TC - O(n * c) 
        # SC - after the idea O(n+c)

        # example 1 - coins = [1,5,10], amount = 12
        
        # Let's dp[n] = min number of coins needed for covering n

        # dp[n] = min_(c<=n) dp[n-c] + 1 - recursive formula that we trust blindly every step  

        dp = []
        dp.append(0)

        for a in range(1, amount+1): 

            dp_nplus = math.inf
            
            for c in coins:
                
                if c <= a:
                    dp_nplus = min(dp[a-c]+1, dp_nplus)

            dp.append(dp_nplus)

        return -1 if dp[amount]==math.inf else dp[amount]

