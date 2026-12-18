# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        def lca(root,p,q):
            if root is None or root==p or root==q:
                return root
            left=lca(root.left,p,q)
            right=lca(root.right,p,q)    
            if left is None:
                return right
            elif right is None:
                return left
            else:
                return root
        ans=lca(root,p,q)
        return ans
                
        