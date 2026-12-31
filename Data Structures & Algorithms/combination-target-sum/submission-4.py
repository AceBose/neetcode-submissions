class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        temp = []
        def dfs(i, currSum):
            if currSum == 0:
                res.append(temp[:])
                return
            
            elif currSum < 0 or i == len(nums):
                return
            
            temp.append(nums[i])
            dfs(i, currSum - nums[i])
            temp.pop()
            dfs(i+1, currSum)
        
        dfs(0,target)
        return res