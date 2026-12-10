from collections import deque


class Solution:

    def leastInterval(self, tasks: list[str], n: int) -> int:
        queue = deque()
        heap = []
        arr = [0] * 26
        
        for task in tasks:
            arr[ord(task) - 65] += 1

        for item in arr:
            if item != 0:
                heapq.heappush_max(heap, item)
        
        count = 0
        while heap or queue:
            count += 1
            if heap:
                popped = heapq.heappop_max(heap) - 1
                if popped > 0:
                    queue.append((popped, count + n))

            if queue and queue[0][1] == count:
                popped = queue.popleft()
                heapq.heappush_max(heap, popped[0])
        return count
            
