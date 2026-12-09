class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        n = len(nums)

        def rec(i, currMax, memo):
            if i in memo:
                return memo[i]
            maxi = 0

            
            for j in range(i + 1, n):
                if nums[j] > currMax:
                    maxi = max(rec(j,  nums[j], memo), maxi)
            memo[i] = maxi + 1
            return maxi + 1
        

        # maximum = 0
        # memo = {}

        # for i in range(n - 1, -1, -1):
        #     if i in memo:
        #         maximum = max(memo[i], maximum)
        #     else:
        #         maximum = max(rec(i, nums[i], memo), maximum)
        #         memo[i] = maximum

        return rec(-1, float('-inf'), {}) - 1

