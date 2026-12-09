class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        
        nums_sum = sum(nums)
        if nums_sum  % 2 != 0:
            return False

        half = nums_sum // 2


        def rec(target, path, last):
            if target == 0:
                return True
            elif target < 0:
                return False

            paths = []
            for i in range(len(nums)):
                if len(path) == 0 or last < i:
                    path.add(i)
                    right_path = rec(target - nums[i], path, i)
                    if right_path:
                        return True
                    path.remove(i)

            return False

        return rec(half, set(), -1)
        # return False



# n = m + k
# m = k
# n = 2m
# elemeents of m are diffirent than eles of k