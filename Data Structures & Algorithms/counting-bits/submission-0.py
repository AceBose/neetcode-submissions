class Solution:
    def countBits(self, n: int) -> List[int]:
        def countOnes(n):
            counter = 0
            while n:
                if n & 1:
                    counter += 1
                n >>=1
            return counter
        res = []
        for i in range(n+1):
            res.append(countOnes(i))
        return res
