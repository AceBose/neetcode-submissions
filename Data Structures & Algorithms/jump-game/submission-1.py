class Solution:
    def canJump(self, nums: List[int]) -> bool:
        memo = {}

        def jump(ind):
            if ind >= len(nums) -1:
                memo[ind] = True
                return True
            
            if ind in memo:
                return memo[ind]
            
            jumpval = nums[ind]
            finishable = False
            for i in range(1, jumpval+1):
                value = jump(ind + i)
                finishable |= value
            
            memo[ind] = finishable
            return memo[ind]
        return jump(0)
            


        

