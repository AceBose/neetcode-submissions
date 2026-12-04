class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) < 2:
            return intervals
        
        res = []
        new_intervals = sorted(intervals, key=lambda x:x[0])
        
        currInterval = new_intervals[0]


        for interval in new_intervals[1:]:
            if currInterval[1] < interval[0]:
                res.append(currInterval)
                currInterval = interval
            
            else:
                currInterval[0] = min(currInterval[0], interval[0])
                currInterval[1] = max(currInterval[1], interval[1])
        
        res.append(currInterval)
        return res