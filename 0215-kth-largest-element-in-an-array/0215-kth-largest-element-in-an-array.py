import heapq
class Solution(object):
    def findKthLargest(self, nums, k):
        res=[]
        for i in nums:
            heapq.heappush(res,i)
            if len(res)>k:
                heapq.heappop(res)
        return res[0]
        