from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()
        fresh = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    queue.append((i,j))
                elif grid[i][j] == 1:
                    fresh += 1
        
        directions = [(1,0),(-1,0),(0,1),(0,-1)]

        if fresh == 0:
            return 0
        
        timer = 0
        while queue:
            level = len(queue)
            for _ in range(level):
                point = queue.popleft()
                for dx in directions:
                    row = point[0] + dx[0]
                    col = point[1] + dx[1]

                    if 0 <= row < len(grid) and 0 <= col < len(grid[0]) and grid[row][col] == 1:
                        grid[row][col] = 2
                        fresh -= 1
                        queue.append((row,col))
            if queue:
                timer += 1
        return timer if fresh == 0 else -1

        
