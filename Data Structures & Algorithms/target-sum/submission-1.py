class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo = {}
        def helper(ind, currSum):
            if ind == len(nums) and currSum == target:
                return 1
            
            if ind == len(nums):
                return 0
            
            if (ind, currSum) in memo:
                return memo[(ind, currSum)]


            memo[(ind, currSum)] = helper(ind + 1, currSum + nums[ind]) + helper(ind + 1, currSum - nums[ind])
            return memo[(ind, currSum)]
        
        return helper(0,0) 