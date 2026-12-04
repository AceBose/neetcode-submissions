class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        path = set()
        def backtrack(r, c, ind):
            if ind == len(word):
                return True
            
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or (r,c) in path or board[r][c] != word[ind]:
                return False
            
            path.add((r,c))
            ret = (backtrack(r + 1, c, ind+1) or
                backtrack(r, c + 1, ind+1) or
                backtrack(r - 1, c, ind+1) or
                backtrack(r, c - 1, ind+1))
            path.remove((r,c))
            return ret
        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == word[0]:
                    if backtrack(r,c,0):
                        return True
        return False
        