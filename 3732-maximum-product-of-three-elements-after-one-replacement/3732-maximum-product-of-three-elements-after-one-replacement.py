class Solution:
    def maxProduct(self, nums):
        nums.sort()
        n = len(nums)

        M = 10**5

        # Case 1: Product includes the replaced element
        arr = sorted(nums, key=abs, reverse=True)

        ans1 = M * abs(arr[0]) * abs(arr[1])

        # Case 2: Product excludes the replaced element
        ans2 = float('-inf')

        if n >= 4:
            ans2 = max(
                nums[-1] * nums[-2] * nums[-3],
                nums[-1] * nums[0] * nums[1]
            )

        return max(ans1, ans2)