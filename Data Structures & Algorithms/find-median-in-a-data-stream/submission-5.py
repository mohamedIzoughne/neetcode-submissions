from collections import deque
class MedianFinder:

    def __init__(self):
        # self.med1 = -1
        # self.med2 = -1
        # self.nums = deque()
        self.small = [] # max heap
        self.large = [] # min heap


    def addNum(self, num: int) -> None:
        if len(self.small) == 0:
            heapq.heappush_max(self.small, num)
            return
        
        if num > self.small[0]:
            heapq.heappush(self.large, num)
        else:
            heapq.heappush_max(self.small, num)

        if len(self.small) - 1 > len(self.large):
            heapq.heappush(self.large, heapq.heappop(self.small))
        
        if len(self.large) - 1 > len(self.small):
            heapq.heappush_max(self.small, heapq.heappop(self.large))



    def findMedian(self) -> float:
        # print(self.nums, self.nums[self.med1], self.nums[self.med2])
        # print(self.small, self.large)
        if (len(self.small) + len(self.large)) % 2 == 0:
            return (self.small[0] + self.large[0]) / 2

        return self.large[0] if len(self.large) > len(self.small) else self.small[0]



