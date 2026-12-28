class Solution(object):
    def maxFrequency(self, nums, k):
        nums.sort()

        left = 0
        windowSum = 0
        ans = 0

        for right in range(len(nums)):

            windowSum += nums[right]

            while nums[right] * (right-left+1) - windowSum > k:
                windowSum -= nums[left]
                left += 1

            ans = max(ans, right-left+1)

        return ans