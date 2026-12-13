class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        

        # isIntersectWithPrev = False
        # isIntersectWithNext = False
        previousInterval = -1
        nextInterval = -1
        isIntersectWithPrev, isIntersectWithNext = False, False

        for i in range(len(intervals)):
            if intervals[i][0] <= newInterval[0] and (i + 1 == len(intervals) or  newInterval[0] <= intervals[i+1][0]):
                isIntersectWithPrev = newInterval[0] <= intervals[i][1]
                previousInterval = i
            
            if nextInterval == -1 and newInterval[1] <= intervals[i][1]:
                isIntersectWithNext = newInterval[1] >= intervals[i][0]
                nextInterval = i

        if isIntersectWithPrev and isIntersectWithNext:
            newInterval = [intervals[previousInterval][0], max(intervals[nextInterval][1], newInterval[1])]

            gap = nextInterval - previousInterval + 1
            while gap:
                intervals.pop(previousInterval)
                gap -= 1
            intervals.insert(previousInterval, newInterval)

        elif isIntersectWithPrev:
            intervals[previousInterval] = [intervals[previousInterval][0], max(intervals[previousInterval][1], newInterval[1])]
        elif isIntersectWithNext:
            intervals[nextInterval] = [newInterval[0], max(intervals[nextInterval][1], newInterval[1])]
        else:
            if nextInterval == -1:
                intervals.append(newInterval)
            else:
                intervals.insert(nextInterval, newInterval)

        return intervals





            # if intervals[i][0] <= newInterval[0] <= intervals[i + 1][0] :
            #     isIntersectWithPrev = newInterval[0] <= intervals[i][1]
            #     isIntersectWithNext = newInterval[1] >= intervals[i+1][0]

            