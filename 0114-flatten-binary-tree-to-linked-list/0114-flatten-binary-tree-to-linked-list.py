class Solution(object):
    def flatten(self, root):
        prev = [None]

        def flat(node):
            if not node:
                return

            flat(node.right)
            flat(node.left)

            node.right = prev[0]
            node.left = None

            prev[0] = node

        flat(root)