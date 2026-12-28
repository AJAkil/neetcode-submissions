# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minCameraCover(self, root: Optional[TreeNode]) -> int:

        cameras = 0
        C = 1
        NM = 2
        M = 3
        def dfs(root):
            nonlocal cameras
            if not root:
                return M # we dont need to monitor the empty children so we consider them as already monitored, in that way they wont accidentally trigger placing a camera at every leaf. and if both leaves are M, the parent would return NM anyway, and it will be covered by the grand parent

            L = dfs(root.left)
            R = dfs(root.right)

            # the cases
            # the take case - when we place a camera?
            if L == NM or R == NM:
                # if either of the children are NM, we place a camera here, for coverage
                cameras += 1
                return C # we just placed a camera at this node

        # skip: if either child has a camera
            if L == C or R == C:
                return M # im monitored either way

        # the final case say where both are Monitored, then? I just return NOT_MONITORED
            if L == M and R == M:
                return NM


    # now wait, if a root has no monitor, like NM, like both children has monitor and the children below them has C which covers the ones above and below, leaving the root with the final case, then we need to place a monitor at the root

        dfs_res = dfs(root)
        if dfs_res == NM:
            cameras += 1

        return cameras

