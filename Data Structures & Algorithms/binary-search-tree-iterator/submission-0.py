# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.order = []
        self.iter = 0

        def dfs(node):
            if not node:
                return
            
            
            dfs(node.left)
            self.order.append(node.val)
            dfs(node.right)


        dfs(root)
        self.n = len(self.order)

            
        

    def next(self) -> int:
        res = self.order[self.iter]
        self.iter += 1
        return res


    def hasNext(self) -> bool:
        if self.iter >= self.n:
            return False
            
        return True



# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()