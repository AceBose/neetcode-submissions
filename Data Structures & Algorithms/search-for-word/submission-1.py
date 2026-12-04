class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        def dfs(i, j, ind):
            if i < 0 or i >= len(board) or j < 0 or j >= len(board[0]):
                return False
            if ind == len(word) - 1 and board[i][j] == word[-1]:
                return True
            
            ret = False
            if word[ind] == board[i][j]:
                board[i][j] = ""
                ret = dfs(i+1,j,ind+1) or dfs(i-1,j,ind+1) or dfs(i,j+1,ind+1) or dfs(i,j-1,ind+1)

                board[i][j] = word[ind]
            
            return ret
        
        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] == word[0]:
                    if(dfs(i,j,0)):
                        return True
        return False

            

