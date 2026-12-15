class Solution(object):
    def rightSideView(self, root):
        res=[]
        def preoder(root,lvl):
            if root is None:
                return 
            if len(res)==lvl:
                res.append(root.val)
            preoder(root.right,lvl+1)
            preoder(root.left,lvl+1)
        preoder(root,0)   
        return res     