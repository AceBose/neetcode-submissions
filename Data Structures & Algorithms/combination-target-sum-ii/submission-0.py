class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        path = []
        resSet = set()
        candidates.sort()
        def dfs(i, currSum):
            if currSum == target:
                resSet.add(tuple(path))
                return
            
            if currSum > target or i == len(candidates):
                return
            
            path.append(candidates[i])
            dfs(i+1, currSum + candidates[i])
            path.pop()
            dfs(i+1, currSum)
        
        dfs(0, 0)
        return [list(res) for res in resSet]
