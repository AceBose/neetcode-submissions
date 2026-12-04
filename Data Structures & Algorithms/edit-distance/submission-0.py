class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        def helper(i, j):
            if i == m:
                return n-j
            if j == n:
                return m-i
            
            if word1[i] == word2[j]:
                return helper(i + 1, j+ 1)
            
            res = min(helper(i, j+ 1), helper(i + 1, j))
            res = min(res, helper(i+1, j+1))
            return res + 1
        return helper(0,0)