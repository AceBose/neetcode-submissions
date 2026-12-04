class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        self.res = 0
        def helper(ind, currSum):
            if ind == len(nums) and currSum == target:
                self.res += 1
                return
            
            elif ind == len(nums):
                return

            helper(ind + 1, currSum + nums[ind])
            helper(ind + 1, currSum - nums[ind])

        helper(0,0)
        return self.res 