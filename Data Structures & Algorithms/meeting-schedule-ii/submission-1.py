"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = sorted([i.start for i in intervals])
        ends = sorted([i.end for i in intervals])
        
        rooms_in_use = 0
        max_rooms = 0
        end_pointer = 0
        
        for start in starts:
            # Free up a room if a meeting ended before this one starts
            if start >= ends[end_pointer]:
                rooms_in_use -= 1
                end_pointer += 1
            
            # Allocate current meeting
            rooms_in_use += 1
            max_rooms = max(max_rooms, rooms_in_use)
        
        return max_rooms


        