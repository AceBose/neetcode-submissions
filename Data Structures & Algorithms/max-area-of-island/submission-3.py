class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        counter = 0

        def dfs(i, j):
            
            if i < 0 or j < 0 or i > len(grid)-1 or j > len(grid[0])-1 or grid[i][j] == 0:
                return 0
            curr = 0
            if grid[i][j] == 1:
                grid[i][j] = 0
                curr = 1
                curr += dfs(i - 1, j)
                curr += dfs(i + 1, j) 
                curr += dfs(i, j - 1) 
                curr += dfs(i, j + 1)
                return curr


        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    counter = max(counter, dfs(i,j))
        return counter