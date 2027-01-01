class Solution(object):
    def maxProduct(self, nums):
        n = len(nums)
        prefix = 1 
        suffix = 1
        maxval = float('-inf')

        for i in range(len(nums)):
            prefix *= nums[i]
            suffix *= nums[n-i-1]
            maxval = max(maxval, max(suffix, prefix))
            if prefix == 0:
                prefix = 1

            if suffix == 0:
                suffix = 1
        return maxval