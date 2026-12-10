class MedianFinder:

    def __init__(self):
        self.med1 = -1
        self.med2 = -1
        self.nums = []

    def addNum(self, num: int) -> None:
        self.nums.append(num)
        if len(self.nums) % 2 == 0:
            self.med2 += 1
        else:
            self.med1 += 1
            self.med2 = self.med1

    def findMedian(self) -> float:
        return (self.nums[self.med1] + self.nums[self.med2]) / 2
        