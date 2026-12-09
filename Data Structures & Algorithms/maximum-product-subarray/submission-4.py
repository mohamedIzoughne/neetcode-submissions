class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = max(nums)
        currMin, currMax = 1, 1

        for n in nums:
            tmp = currMax
            currMax = max(n * currMax, n * currMin, n)
            currMin = min(n * tmp, n * currMin, n)

            res = max(currMax, res)
        return res

