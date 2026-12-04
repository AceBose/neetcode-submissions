class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        d = dict()
        for num in nums:
            if num in d:
                return True
            d[num] = num
        return False
        
