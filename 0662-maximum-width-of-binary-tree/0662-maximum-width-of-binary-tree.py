from collections import deque

class Solution(object):
    def widthOfBinaryTree(self, root):
        if root is None:
            return 0
        q = deque([(root, 0)])
        ans = 0
        while q:
            size = len(q)
            first = q[0][1]
            last = 0

            for i in range(size):
                node, idx = q.popleft()

                idx -= first
                last = idx

                if node.left:
                    q.append((node.left, 2 * idx))

                if node.right:
                    q.append((node.right, 2 * idx + 1))

            ans = max(ans, last + 1)

        return ans