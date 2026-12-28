import heapq

class Solution(object):
    def topKFrequent(self, nums, k):
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        heap = [(-v, key) for key, v in freq.items()]
        heapq.heapify(heap)

        ans = []

        for _ in range(k):
            ans.append(heapq.heappop(heap)[1])

        return ans