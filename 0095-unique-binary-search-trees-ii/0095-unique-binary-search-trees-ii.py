# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution(object):
    def generateTrees(self, n):

        def generate(start, end):

            if start > end:
                return [None]

            res = []

            for i in range(start, end + 1):

                leftTrees = generate(start, i - 1)
                rightTrees = generate(i + 1, end)

                for left in leftTrees:
                    for right in rightTrees:

                        root = TreeNode(i)

                        root.left = left
                        root.right = right

                        res.append(root)

            return res

        return generate(1, n)