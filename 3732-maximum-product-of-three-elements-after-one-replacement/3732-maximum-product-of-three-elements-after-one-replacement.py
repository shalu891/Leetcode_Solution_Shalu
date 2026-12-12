class Solution(object):
    def maxProduct(self, nums):
        nums.sort(key=abs)
        return abs(nums[-1] * nums[-2]) * 100000