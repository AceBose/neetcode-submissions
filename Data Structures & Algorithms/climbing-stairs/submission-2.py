class Solution:
    def climbStairs(self, n: int) -> int:
        # if n == 1:
        #     return 1
        # if n == 2:
        #     return 2
        # if n == 0:
        #     return 0
        # dp = [0] * (n+1)
        # dp[1] = 1
        # dp[2] = 2
        # for i in range(3,n+1):
        #     dp[i] = dp[i-1] + dp[i-2]
        
        # return dp[n]

        memo = {0:0, 1:1, 2:2}

        def helper(n):
            if n in memo:
                return memo[n]

            ret = helper(n-1) + helper(n-2)
            memo[n] = ret
            return ret
        
        return helper(n)










        # memo = {1:1, 
        #         2:2}
        # def helper(n):
        #     if n == 1:
        #         return 1
        #     if n == 2:
        #         return 2
            
        #     if n in memo:
        #         return memo[n]
            
            
        #     ret = helper(n-1) + helper(n-2)
        #     memo[n] = ret
        #     return ret
        # return helper(n)
