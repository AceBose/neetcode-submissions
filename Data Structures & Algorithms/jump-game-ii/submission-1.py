class Solution:
    def jump(self, nums: List[int]) -> int:
        memo = {}
        finale_index = len(nums)-1
        def jumpHelper(ind: int):
            if ind == finale_index:
                return 0
            
            if ind >=len(nums) or nums[ind] == 0:
                return float("inf")
            
            if ind in memo:
                return memo[ind]
            
            minJump = float("inf")
            for jump_length in range(1,nums[ind]+1):
                minJump = min(minJump,jumpHelper(ind + jump_length) + 1)
            
            memo[ind] = minJump
            return memo[ind]
        return jumpHelper(0)