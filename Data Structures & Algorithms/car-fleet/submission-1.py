class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos_speed_arr = sorted(zip(position, speed), key=lambda x:x[0], reverse=True)
        
        fleets = 1
        stack = []
        for pos, spd in pos_speed_arr:
            stack.append((target - pos)/ spd)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
            
        return len(stack)
