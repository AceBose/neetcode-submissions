class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []


        def dfs(idx, currSum, path):
            if currSum == target:
                result.append(path[:])
                return
            
            elif currSum > target or idx >= len(nums):
                return


            
            
            newSum = currSum + nums[idx]
            path.append(nums[idx])
            dfs(idx, newSum, path)

            path.pop()
            dfs(idx + 1, currSum, path)
        

        dfs(0,0, [])
        return result

