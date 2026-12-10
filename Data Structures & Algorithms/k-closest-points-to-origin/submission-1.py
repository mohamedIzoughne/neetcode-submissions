import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        heap = []
        for point in points:
            distance = math.sqrt(point[0]**2 + point[1]**2)
            heapq.heappush_max(heap, (distance, point))
            if len(heap) > k:
                heapq.heappop_max(heap)
        

        return [ele[1] for ele in heap]   