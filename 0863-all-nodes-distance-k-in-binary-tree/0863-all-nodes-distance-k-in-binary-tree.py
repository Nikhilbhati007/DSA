# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
from collections import deque
class Solution(object):
    def distanceK(self, root, target, k):
        parent = {}
        q = deque([root])
        parent[root] = None

        # Step 1: Build parent pointers
        while q:
            node = q.popleft()

            if node.left:
                parent[node.left] = node
                q.append(node.left)

            if node.right:
                parent[node.right] = node
                q.append(node.right)

        # Step 2: BFS from target
        q = deque([target])
        visited = set()
        visited.add(target)

        dist = 0

        while q:

            if dist == k:
                return [node.val for node in q]

            for _ in range(len(q)):

                node = q.popleft()

                for nei in (node.left, node.right, parent[node]):

                    if nei and nei not in visited:
                        visited.add(nei)
                        q.append(nei)

            dist += 1

        return []
        