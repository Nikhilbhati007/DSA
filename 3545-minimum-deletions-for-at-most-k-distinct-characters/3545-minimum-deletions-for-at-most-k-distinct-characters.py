class Solution(object):
    def minDeletion(self, s, k):
        freq = {}

        for i in s:
            freq[i] = freq.get(i, 0) + 1

        if len(freq) <= k:
            return 0

        arr = sorted(freq.values())

        ans = 0
        for i in range(len(freq) - k):
            ans += arr[i]

        return ans