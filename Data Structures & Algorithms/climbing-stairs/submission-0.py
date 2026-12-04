class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {1:1, 
                2:2}
        def helper(n):
            if n == 1:
                return 1
            if n == 2:
                return 2
            
            if n in memo:
                return memo[n]
            
            
            ret = helper(n-1) + helper(n-2)
            memo[n] = ret
            return ret
        return helper(n)
