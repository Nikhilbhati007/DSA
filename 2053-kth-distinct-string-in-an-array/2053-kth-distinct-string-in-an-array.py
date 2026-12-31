class Solution(object):
    def kthDistinct(self, arr, k):
        freq = {}
        for i in arr:
            freq[i] = freq.get(i, 0) + 1
        j = 0
        i = 0
        while j < k and i < len(arr):
            if freq[arr[i]] == 1:
                j += 1
                if j == k:
                    return arr[i]
            i += 1

        return ""