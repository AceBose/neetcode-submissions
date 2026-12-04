class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        # x1, y1
        # x2, y2

        #case 1: x1 < x2 and y1 < x1 : New Interval is after
        # case2: x1 < x2 and y1 > y2 : New Interval is merged into current interval
        # case 3: x1 > x2 and y1 > y2: New Interval beginning in min of intrerval 2
        # case 4: x1 < x2 and y1 < y2: New Interval beginning in min of intrerval 2
        res = []
        for interval in intervals:
            if interval[1] < newInterval[0]:
                res.append(interval)
                continue

            elif interval[0] > newInterval[1]:
                res.append(newInterval)
                newInterval = interval
            
            elif interval[1] >= newInterval[0]:
                newInterval[0] = min(newInterval[0], interval[0])
                newInterval[1] = max(newInterval[1], interval[1])
            

        
        res.append(newInterval)
        return res