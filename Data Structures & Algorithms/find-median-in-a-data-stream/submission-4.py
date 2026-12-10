from collections import deque
class MedianFinder:

    def __init__(self):
        self.med1 = -1
        self.med2 = -1
        self.nums = deque()

    def add_ordered(self, num):
        self.nums.append(num)

        if len(self.nums) > 1:
            j = len(self.nums) - 1
            i = len(self.nums) - 2
            while j >= 0 and i >= 0 and self.nums[j] < self.nums[i]:
                self.nums[j], self.nums[i] = self.nums[i], self.nums[j]
                j -= 1
                i -= 1


    def addNum(self, num: int) -> None:
        # self.nums.append(num)
        self.add_ordered(num)
        
        if len(self.nums) == 4:
            self.nums.popleft()
            self.nums.pop()
            self.med1 = 0
            self.med2 = 1  
        elif len(self.nums) % 2 == 0:
            self.med2 += 1
        else:
            self.med1 += 1
            self.med2 = self.med1

    def findMedian(self) -> float:
        # print(self.nums, self.nums[self.med1], self.nums[self.med2])
        return (self.nums[self.med1] + self.nums[self.med2]) / 2



