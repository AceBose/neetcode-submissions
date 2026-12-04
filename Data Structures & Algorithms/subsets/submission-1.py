class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []
        l = len(nums)

        def dfs(idx):
            if idx >= l:
                copy = subset.copy()
                result.append(copy)
                return
            
            subset.append(nums[idx])
            dfs(idx + 1)
            subset.pop()
            dfs(idx + 1)
        
        dfs(0)
        return result