class Solution(object):
    def insertIntoBST(self, root, val):
        def insert(root, val):
            if root is None:
                return TreeNode(val)

            if root.val > val:
                root.left = insert(root.left, val)
            else:
                root.right = insert(root.right, val)

            return root

        return insert(root, val)