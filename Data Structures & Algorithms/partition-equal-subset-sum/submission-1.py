class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        
        nums_sum = sum(nums)
        if nums_sum  % 2 != 0:
            return False

        half = nums_sum / 2


        def rec(target, path, last, memo):

            if target in memo:
                return []
            if target == 0:
                return [path.copy()]
            elif target < 0:
                return False

            paths = []
            for i in range(len(nums)):
                if len(path) == 0 or last < i:
                    path.add(i)
                    right_path = rec(target - nums[i], path, i, memo)
                    if right_path:
                        paths.extend(right_path)
                    path.remove(i)

            memo[target] = paths
            return paths

        paths = rec(half, set(), -1, {})
        for i in range(len(paths)):
            for j in range(len(paths)):
                if i != j and len(paths[i].intersection(paths[j])) == 0:
                    return True
        return False



# n = m + k
# m = k
# n = 2m
# elemeents of m are diffirent than eles of k