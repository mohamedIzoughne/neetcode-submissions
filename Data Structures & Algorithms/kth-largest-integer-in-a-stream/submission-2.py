class KthLargest:

# heapq.heapify
# heapq.heappop
# heapq.heappush
    def __init__(self, k: int, nums: List[int]):
        self.minheap = nums
        heapq.heapify(self.minheap)

        while len(self.minheap) > k:
            heapq.heappop(self.minheap)
        

    def add(self, val: int) -> int:
        
        heapq.heappush(self.minheap, val)
        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)
        return self.minheap[0]



        
