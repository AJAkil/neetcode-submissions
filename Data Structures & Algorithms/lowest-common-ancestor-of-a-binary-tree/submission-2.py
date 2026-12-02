# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':

        if root is None or root is p or root is q:
            return root # handles if one of the subtree root is either p or q case and also if we find p or q along a right or left path

        L = self.lowestCommonAncestor(root.left, p, q)
        R = self.lowestCommonAncestor(root.right, p, q)

        if L and R:
            # we have found both in either parts (p -q or q-p):
            return root

        return L or R # we return what we found either way, if both are Null, we return Null here either way.
        