class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        table = [0] * n

        negative_ind = -1
        max_ind = 0

        for i in range(n):
            updated_max_ind = max_ind
            table[i] = nums[i]

            if table[i] < 0:
                if negative_ind == -1:
                    negative_ind = i
                    continue
                
                target = -1 if negative_ind == 0 else negative_ind - 2
                for j in range(i - 1, target, -1): # could be -2
                    table[i] = table[i] * table[j]

                negative_ind = -1
            else:
                for j in range(i - 1, max_ind - 1, -1):
                    if table[j] < 0:
                            break
                    table[i] = table[i] * table[j]

            if table[i] >= table[max_ind]:
                max_ind = i


        return table[max_ind]