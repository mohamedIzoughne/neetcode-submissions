class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        
        intervals.sort(key= lambda x: x[0])

        res = [-1] * len(queries)
        mapping = {}

        for i in range(len(queries)):
            mapping[queries[i]] = i
        
        queries.sort()
        minHeap = []
        j = 0

        for query in queries:
            # for i in range(j, len(intervals)):
            while j < len(intervals) and intervals[j][1] >= query >= intervals[j][0]:
                distance = intervals[j][1] - intervals[j][0] + 1
                heapq.heappush(minHeap, (distance, intervals[j][1]))
                j += 1
            
            popped = heapq.heappop(minHeap)
            while minHeap and popped[1] < query:
                popped = heapq.heappop(minHeap)
            
            if popped[1] >= query:
                heapq.heappush(minHeap, popped)
                res[mapping[query]] = popped[0]
            
        return res


            
            