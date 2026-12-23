# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        def lca(root,p,q):
            if root is None:
                return None
            curr=root.val
            if curr<p.val and curr<q.val:
                return lca(root.right,p,q)
            if curr>p.val and curr>q.val:
                return lca(root.left,p,q)
            return root
        ans=lca(root,p,q)
        return ans
