class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {0:0}
        def helper(amount):
            if amount == 0:
                return 0
            
            if amount in memo:
                return memo[amount]
            
            minCoins = float("inf")
            for coin in coins:
                if amount - coin >= 0:
                    minCoins = min(minCoins, 1 + helper(amount - coin))
            memo[amount] = minCoins
            return memo[amount]
        
        minCoins = helper(amount)
        return -1 if minCoins == float("inf") else minCoins
