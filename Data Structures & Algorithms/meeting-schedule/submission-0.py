"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals or len(intervals) == 1:
            return True

        # Sort by start time
        sorted_intervals = sorted(intervals, key=lambda x: x.start)
        prevEnd = sorted_intervals[0].end

        for interval in sorted_intervals[1:]:
            if interval.start < prevEnd:
                return False
            prevEnd = interval.end

        return True