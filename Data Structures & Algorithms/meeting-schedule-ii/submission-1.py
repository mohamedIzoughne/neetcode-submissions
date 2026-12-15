"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        intervals.sort(key=lambda x: x.start)
        if len(intervals) == 0:
            return 0
            
        heap = [intervals[0].end]
        minimum = 1

        for i in range(1, len(intervals)):
            while heap and heap[0] <= intervals[i].start:
                heapq.heappop(heap)
            
            heapq.heappush(heap, intervals[i].end)
            minimum = max(len(heap), minimum)
        
        return minimum
