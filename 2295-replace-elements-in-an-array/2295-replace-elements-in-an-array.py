class Solution(object):
    def arrayChange(self, nums, operations):
        pos = {val: i for i, val in enumerate(nums)}
        
        for old, new in operations:
            idx = pos[old]
            nums[idx] = new
            del pos[old]
            pos[new] = idx
            
        return nums