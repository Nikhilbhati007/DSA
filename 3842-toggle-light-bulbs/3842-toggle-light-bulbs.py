class Solution(object):
    def toggleLightBulbs(self, bulbs):
        res=[]
        freq={}
        for i in bulbs:
            freq[i]=freq.get(i,0)+1
        for i,j in freq.items():
            if j%2!=0:
                res.append(i)
        res.sort()
        return res
        