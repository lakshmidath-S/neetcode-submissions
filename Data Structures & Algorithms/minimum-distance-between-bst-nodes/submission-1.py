# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        prev=None
        minval=float("inf")
        def dfs(node):
            nonlocal prev,minval
            if not node:
                return 
            dfs(node.left)
            if prev is not None:
                minval=min(minval,node.val-prev)
            prev=node.val
            dfs(node.right)
        dfs(root)
        return minval