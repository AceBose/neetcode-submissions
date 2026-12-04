class Solution:
    def canJump(self, nums: List[int]) -> bool:
        memo = {}
        finale_index = len(nums)-1
        def jump(ind: int):
            if ind == finale_index:
                return True
            
            if nums[ind] == 0:
                return False
            
            ret = False
            for jump_length in range(1,nums[ind]+1):
                ret |= jump(ind + jump_length)
                if ret:
                    break
            
            return ret
        return jump(0)


        

