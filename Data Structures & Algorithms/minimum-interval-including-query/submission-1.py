from collections import defaultdict
import heapq
from typing import List


class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key=lambda x: x[0])

        res = [-1] * len(queries)
        mapping = defaultdict(list)

        for i in range(len(queries)):
            mapping[queries[i]].append(i)

        queries.sort()
        minHeap = []
        j = 0

        for query in queries:
            while j < len(intervals) and  query >= intervals[j][0]:
                distance = intervals[j][1] - intervals[j][0] + 1
                heapq.heappush(minHeap, (distance, intervals[j][1]))
                j += 1

            while minHeap and minHeap[0][1] < query:
                heapq.heappop(minHeap)

            if minHeap and minHeap[0][1] >= query:
                for idx in mapping[query]:
                    res[idx] = minHeap[0][0]
            elif minHeap:
                heapq.heappop(minHeap)

        return res