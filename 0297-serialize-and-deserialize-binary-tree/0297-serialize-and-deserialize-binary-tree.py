from collections import deque

class Codec:
    def serialize(self, root):
        q = deque([root])
        s = ""

        while q:
            node = q.popleft()

            if node is None:
                s += "#,"
            else:
                s += str(node.val) + ","
                q.append(node.left)
                q.append(node.right)

        return s

    def deserialize(self, data):
        if not data:
            return None

        values = data.split(",")

        if values[0] == "#":
            return None

        root = TreeNode(int(values[0]))

        q = deque([root])
        i = 1

        while q:
            node = q.popleft()

            # Left child
            if values[i] != "#":
                left = TreeNode(int(values[i]))
                node.left = left
                q.append(left)

            i += 1

            # Right child
            if values[i] != "#":
                right = TreeNode(int(values[i]))
                node.right = right
                q.append(right)

            i += 1

        return root
        