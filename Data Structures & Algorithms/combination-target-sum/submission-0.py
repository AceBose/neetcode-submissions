class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        path = []
        def dfs(i, currSum):
            if currSum == target:
                res.append(path.copy())
                return
            if currSum > target or i == len(nums):
                return

            # Choose nums[i]
            path.append(nums[i])
            dfs(i, currSum + nums[i])  # allow reuse of nums[i]
            path.pop()

            # Skip nums[i]
            dfs(i + 1, currSum)
            
        
        dfs(0, 0)
        return res

