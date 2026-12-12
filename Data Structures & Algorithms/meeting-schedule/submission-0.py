"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        def isConflict(interval1, interval2):
            if interval2.start <= interval1.start < interval2.end or interval1.start <= interval2.start < interval1.end:
                return True
            return False




        for i in range(len(intervals)):
            for j in range(i+1, len(intervals)):
                if isConflict(intervals[i], intervals[j]):
                    return False
        
        return True