# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        lca = None

        def dfs(node):
            nonlocal lca
            if not node:
                # base case, if we are at null at leaf nodes
                return [False, False]
            
            if lca:
                return [True, True]


            # p = 12 q = 10
            l = dfs(node.left) # [T,F] # [F, T]
            r = dfs(node.right) # [F,T] # [T, F]
            res = [l[0] or r[0] or (node.val == p.val), r[1] or l[1] or (node.val == q.val)]

            # we set lca when both p and q has been found as decendents from the current node
            if res[0] and res[1] and not lca:
                lca = node # we set this, for the only time, when both left and right subtree has found p and q as decendents

            return res # this will be a tuple (is_p, is_q)


        dfs(root)
        return lca