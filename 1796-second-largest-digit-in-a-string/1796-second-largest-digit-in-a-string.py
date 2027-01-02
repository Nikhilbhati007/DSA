class Solution(object):
    def secondHighest(self, s):
        ans=set()
        for i in s:
            if i.isdigit():
                ans.add(int(i))
        if len(ans) < 2:
            return -1

        ans = sorted(ans)
        return ans[-2]