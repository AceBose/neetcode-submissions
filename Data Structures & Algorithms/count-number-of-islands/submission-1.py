class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        counter = 0
        def dfs(r, c):
            directions = [(1,0), (-1, 0), (0,1), (0,-1)]
            grid[r][c] = "2"
            for dx in directions:
                row = r + dx[0]
                col = c + dx[1]
                
                if 0 <= row < len(grid) and 0 <= col < len(grid[0]) and grid[row][col] == "1":
                    dfs(row, col)

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1":
                    dfs(r,c)
                    counter += 1
        
        return counter
        
        
        