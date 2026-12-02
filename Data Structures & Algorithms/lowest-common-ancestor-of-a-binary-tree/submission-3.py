# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        parent = {root: None} # parent pointer set that points from node to parent
        Q = deque()
        Q.append(root)

        while p not in parent or q not in parent:
            node = Q.popleft()
            if node.left:
                parent[node.left] = node
                Q.append(node.left)
            if node.right:
                parent[node.right] = node
                Q.append(node.right)

        # now we traverse upward from p
        ancestor = set()
        par = p

        while par:
            ancestor.add(par)
            par = parent[par]
            
        
        lca = q

        while lca:
            lca = parent[lca]
            if lca in ancestor:
                return lca

