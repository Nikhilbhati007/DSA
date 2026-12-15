class Solution(object):
    def findBottomLeftValue(self, root):
        res = [0]
        max_level = [-1]

        def preorder(root, level):
            if root is None:
                return

            if level > max_level[0]:
                max_level[0] = level
                res[0] = root.val

            preorder(root.left, level + 1)
            preorder(root.right, level + 1)

        preorder(root, 0)
        return res[0]