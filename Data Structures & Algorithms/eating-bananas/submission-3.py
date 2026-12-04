import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxBanana = max(piles)

        def checkHeuristic(k):
            hours = 0
            for pile in piles:
                hours += math.ceil(pile / k)
            return hours <= h

        left = 1
        right = maxBanana
        while left < right:
            mid = (left + right)//2
            if checkHeuristic(mid) == True:
                right = mid
            else:
                left = mid + 1
        
        return right
