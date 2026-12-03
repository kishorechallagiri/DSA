class Solution(object):
    def sortedSquares(self, nums):
        l = 0
        r = len(nums) - 1
        res = [0]*len(nums)
        k = len(nums) - 1
        while l <= r:
            sq1 = nums[r]*nums[r]
            sq2 = nums[l] * nums[l]
            if sq1 > sq2:
                res[k] = sq1
                r -= 1
                k -= 1

                
            else:
                res[k] = sq2
                k -= 1
                l += 1
                
        return  res       


        