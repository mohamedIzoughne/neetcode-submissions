class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        intervals.sort(key=lambda x: x[0])
        minimum = intervals[0][1]
        counter = 0
        for i in range(1, len(intervals)):
            if minimum > intervals[i][0]:
                counter += 1
                minimum = min(minimum, intervals[i][1])
            else:
                minimum = intervals[i][1]

        return counter
            