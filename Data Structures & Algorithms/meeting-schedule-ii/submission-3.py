"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        sorted_starts = sorted([interval.start for interval in intervals])
        sorted_ends = sorted([interval.end for interval in intervals])
        counter = 0
        end_pointer = 0
        max_days = 0
        for start in sorted_starts:
            if start >= sorted_ends[end_pointer]:
                counter -= 1
                end_pointer += 1
            counter += 1
            max_days = max(max_days, counter)
        return max_days


        