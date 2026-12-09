class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        
        nums_sum = sum(nums)
        if nums_sum  % 2 != 0:
            return False

        half = nums_sum / 2

        paths = []
        def rec(target, path, last):

            if target == 0:
                paths.append(path.copy())
                return
            elif target < 0:
                return
        
            for i in range(len(nums)):
                if len(path) == 0 or last > i:
                    path.add(i)
                    rec(target - nums[i], path, i)
                    path.remove(i)


        rec(half, set(), -1)

        for i in range(len(paths)):
            for j in range(len(paths)):
                if i != j and len(paths[i].intersection(paths[j])) == 0:
                    return True

        # print(paths)
        # for path in paths:
        #     summation = 0
        #     for i in range(len(nums)):
        #         if i not in path:
        #             summation += nums[i]
        #     if summation == half:
        #         return True
        return False




# n = m + k
# m = k
# n = 2m
# elemeents of m are diffirent than eles of k