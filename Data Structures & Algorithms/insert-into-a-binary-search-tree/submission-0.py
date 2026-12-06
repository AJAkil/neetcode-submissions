# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root:
            # base case, now we can insert
            return TreeNode(val)

        if val > root.val:
            # recurse right
            root.right = self.insertIntoBST(root.right, val) # this may reassign the current right node but with inserted node?
        else:
            # recurse left 
            root.left = self.insertIntoBST(root.left, val) # same case here?

        return root
        