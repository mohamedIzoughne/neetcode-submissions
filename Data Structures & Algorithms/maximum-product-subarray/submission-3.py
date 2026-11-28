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
                
                table[i] *= table[negative_ind] 
                if negative_ind != i - 1:
                    table[i] *= table[i - 1]
                if negative_ind > 0 and table[negative_ind - 1] != 0:
                    table[i] *= table[negative_ind - 1]

                negative_ind = -1
            elif table[i] == 0:
                negative_ind = -1
            else:
                table[i] = table[i] * table[i - 1] if i - 1 >= 0 and table[i - 1] > 0 else table[i]

            if table[i] >= table[max_ind]:
                max_ind = i

        return table[max_ind]

