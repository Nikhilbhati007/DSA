class Solution(object):
    def kthSmallest(self, root, k):
        cnt = [0]

        def inorder(node):
            if node is None:
                return None

            left = inorder(node.left)
            if left is not None:
                return left

            cnt[0] += 1

            if cnt[0] == k:
                return node.val

            return inorder(node.right)

        return inorder(root)