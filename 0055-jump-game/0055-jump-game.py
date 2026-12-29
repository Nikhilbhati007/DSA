class Solution(object):
    def canJump(self, nums):
        maxidx=0
        for i in range(len(nums)):
            if i>maxidx:
                return False
            maxidx=max(maxidx,i+nums[i])      
        return True