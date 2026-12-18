# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        stack=[]
        def dfs(node):
            if not node:
                return
            if node:
                stack.append(node.val)
            if node.left:
                dfs(node.left)
            if node.right:
                dfs(node.right)
        dfs(root)
        stack.sort()
        i=0
        j=1
        minval=float('inf')
        for i in range(len(stack)-1):
            minval=min(minval,stack[i+1]-stack[i])
        return minval


