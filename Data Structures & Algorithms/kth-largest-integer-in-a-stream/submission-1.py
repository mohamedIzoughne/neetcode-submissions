class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.nums = sorted(nums)
        self.k = k

    def add(self, val: int) -> int:
        
        self.nums.append(val)
        i = len(self.nums) - 1
        j = len(self.nums) - 2
        while j >= 0 and self.nums[j] > self.nums[i]:
            # switch
            self.nums[i], self.nums[j] = self.nums[j], self.nums[i]
            i = j
            j -= 1
        return self.nums[-self.k]

        
