class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        len_x = len(grid)
        len_y = len(grid[0])
        islands = 0
        def dfs(row, col):
            grid[row][col] = "2"
            direction = [(1, 0), (-1,0), (0, 1), (0, -1)]

            for dx, dy in direction:
                nx, ny = row + dx, col + dy

                if 0 <= nx < len_x and 0 <= ny < len_y and grid[nx][ny] == "1":
                    dfs(nx, ny)
        
        for i in range(len_x):
            for j in range(len_y):
                if grid[i][j] == "1":
                    dfs(i, j)
                    islands += 1
        
        return islands