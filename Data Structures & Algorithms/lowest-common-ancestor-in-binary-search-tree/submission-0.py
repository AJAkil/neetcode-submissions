# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        if root is None or root is p or root is q:
            return root
        

        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        elif p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right, p, q)
        else:
            # they are both p-q or q-p either side of the root
            L = self.lowestCommonAncestor(root.left, p, q)
            R = self.lowestCommonAncestor(root.right, p, q)

        if L and R:
            return root


        return L or R