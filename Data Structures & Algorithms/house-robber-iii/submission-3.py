# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        memo = { }
        def dfs(root):
            if not root:
                return 0 # since im maximizing over a value so return 0 if we are at non node

            if root in memo:
                return memo[root]

            res = root.val

            # The recursions for taking
            L, R = 0,0
            if root.left:
                L = dfs(root.left.left) + dfs(root.left.right)

            if root.right:
                R = dfs(root.right.left) + dfs(root.right.right)


            memo[root] = max(dfs(root.left) + dfs(root.right), res + L + R)


            return memo[root]


        return dfs(root)
