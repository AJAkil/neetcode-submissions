# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(root):
            if not root:
                return [0,0]

            L_s, L_t = dfs(root.left)
            R_s, R_t = dfs(root.right)

            take_root = root.val + L_s + R_s

            # now the tricky part. We need to know what happens if we skipped the current root. Now the recursions gave us both for L and R if we take L and R or skip them. Now think about it, if we just did L_t + R_t it means that both these L and R childrens are taken or more clearly, the values they returned from their own subtree recursions are always the take path from these L and R nodes. But thats wrong. Because, within these subtrees, there has to be a choice of whether we take or skip FROM the L and R nodes INDIVIDUALLY. So, we have a decision here, for these subtree L and R nodes, INDIVIDUALLY, we have to use max between their internal choices, which we have it here as L_s and L_t. same for R. now why this didnt happen in memo or normal recursion? it did, it just happened down the revursive call like when we did dfs(root.left) + dfs(root.right) internallty down the tree they had max calls we just didnt handle that in the root node. Now we handle all the things in the root node.

            skip_root = max(L_s, L_t) + max(R_s, R_t)

            return [skip_root, take_root]

        
        return max(dfs(root))