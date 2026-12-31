class Solution(object):
    def findCenter(self, edges):
        u, v = edges[0]

        for i, j in edges[1:]:
            if i == u or j == u:
                return u
            elif i == v or j == v:
                return v