class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        

        intervals.sort(key = lambda x: x[0])
        res = [intervals[0]]
        # current = intervals[0]

        for i in range(1, len(intervals)):

            if intervals[i][0] <= res[-1][1]:
                res[-1][1] = max(intervals[i][1], res[-1][1])
            else:
                res.append(intervals[i])

            # if current[1] < intervals[i][0]:
            #     res.append(current)
            #     current = intervals[i]
            # elif current[0] > intervals[i][1]:
            #     res.append(intervals[i])
            # else:
            #     current = [min(current[0], intervals[i][0]), max(current[1], intervals[i][1])]
        
        # res.append(current)
        return res