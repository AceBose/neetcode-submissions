class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        if len(temperatures) == 1:
            return [0]

        days = [0]* len(temperatures)
        
        mono_stack = [(temperatures[0],0)]
        
        for idx, temp in enumerate(temperatures[1:]):
            while mono_stack and temp > mono_stack[-1][0]:
                old_temp = mono_stack.pop()
                days[old_temp[1]] = idx + 1 - old_temp[1]
            mono_stack.append((temp ,idx + 1))

        return days