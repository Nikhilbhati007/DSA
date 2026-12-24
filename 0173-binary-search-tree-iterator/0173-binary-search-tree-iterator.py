class BSTIterator(object):

    def __init__(self, root):
        self.mystk = []
        self.pushall(root)

    def pushall(self, node):
        while node:
            self.mystk.append(node)
            node = node.left

    def next(self):
        tempnode = self.mystk.pop()
        self.pushall(tempnode.right)
        return tempnode.val

    def hasNext(self):
        return len(self.mystk) > 0