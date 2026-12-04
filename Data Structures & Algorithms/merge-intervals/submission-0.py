class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) == 0 or len(intervals) == 1:
            return intervals

        sorted_intervals = sorted(intervals, key=lambda x:x[0])
        res = []
        curr_interval = sorted_intervals[0]
        for interval in sorted_intervals[1:]:
            if interval[0] > curr_interval[1]:
                res.append(curr_interval)
                curr_interval = interval
            
            else:
                curr_interval[0] = min(curr_interval[0], interval[0])
                curr_interval[1] = max(curr_interval[1], interval[1])
        res.append(curr_interval)
        return res