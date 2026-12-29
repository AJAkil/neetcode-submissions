# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def mergeTrees(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> Optional[TreeNode]:

        def dfs(u,v):
            value = 0
            new_node = None
            if u and v:
                value = u.val + v.val
            elif u is None and v is not None:
                return v
            elif v is None and u is not None:
                return u
            else: 
                # both are none, nothing to combine
                new_node = None
                return new_node

            L = dfs(u.left, v.left)
            R = dfs(u.right, v.right)

            new_node = TreeNode(value, L, R)

            return new_node

        return dfs(root1, root2)



            
            
        