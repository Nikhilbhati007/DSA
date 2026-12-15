from collections import deque
class Solution(object):
    def zigzagLevelOrder(self, root):
        res=[]
        def zigzag(root):
            if root is None:
                return res
            q=deque([root])
            flag=0
            while q:
                lvl=[]
                n=len(q)
                for i in range(n):
                    node=q.popleft()
                    lvl.append(node.val)
                    if node.left:
                        q.append(node.left)
                    if node.right:
                        q.append(node.right)
                if flag==1:
                    lvl.reverse()
                res.append(lvl)
                flag = 1 - flag
        zigzag(root)
        return res

        
                
        
