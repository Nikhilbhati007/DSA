class Solution(object):
    def frequencySort(self, s):
        freq = {}

        for i in s:
            freq[i] = freq.get(i, 0) + 1

        sorted_chars = sorted(freq, key=lambda x: freq[x], reverse=True)

        ans = ""

        for i in sorted_chars:
            ans += i * freq[i]

        return ans