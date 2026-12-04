class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
        def dfs(r, c):
            directions = [(1,0), (0,1), (-1, 0), (0, -1)]
            grid[r][c] = 2
            area_counter = 1
            for dx in directions:
                row, col  = r + dx[0], c + dx[1]
                if 0 <= row < len(grid) and 0 <= col < len(grid[0]) and grid[row][col] == 1:
                    area_counter += dfs(row, col)
            return area_counter
        
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    maxArea = max(maxArea, dfs(r,c))
        return maxArea
