import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        heap = []
        for point in points:
            distance = math.sqrt(point[0]**2 + point[1]**2)
            print('distances:', point, distance)
            heapq.heappush_max(heap, (distance, point))
        
        print(heap)
        while len(heap) > k:
            ele = heapq.heappop_max(heap)
            print(ele)

        return [ele[1] for ele in heap]   