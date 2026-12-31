class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        temp = []
        def dfs(i, currSum):
            if currSum == target:
                res.append(temp[:])
                return
            
            elif currSum > target or i == len(nums):
                return
            
            temp.append(nums[i])
            dfs(i, currSum + nums[i])
            temp.pop()
            dfs(i+1, currSum)
        
        dfs(0,0)
        return res