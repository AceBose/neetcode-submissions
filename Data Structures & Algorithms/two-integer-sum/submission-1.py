class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dictionary = {}

        for idx,num in enumerate(nums):
            diff = target - num
            if diff in dictionary:
                return [dictionary[diff], idx]
            
            else:
                dictionary[num] = idx
        
        return []