class Solution(object):
    def bstFromPreorder(self, preorder):
        i = [0]
        ub = float('inf')

        def build(arr, i, ub):
            if i[0] == len(arr) or arr[i[0]] > ub:
                return None

            root = TreeNode(arr[i[0]])
            i[0] += 1

            root.left = build(arr, i, root.val)
            root.right = build(arr, i, ub)

            return root

        return build(preorder, i, ub)