class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        x_set = set()

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    x_set.add((i,j))
                    

        
        for x,y in x_set:
            for i in range(len(matrix)):
                matrix[i][y] = 0
            for i in range(len(matrix[0])):
                matrix[x][i] = 0
        


        
        