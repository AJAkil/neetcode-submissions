# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = float('-inf')

        def dfs(node):
            nonlocal res # for anything outside the recursion, safe to use this 
            if not node:
                return 0 # it contrinutes nothing	

            L = max(0, dfs(node.left))
            R = max(0, dfs(node.right))


            res = max(res, node.val + L + R)

            # then the tricky part, return the best of the L and R children for path extension, else it wont be a valiid path
            return node.val + max(L, R)


        dfs(root)
        return res
