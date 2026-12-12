# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if root is None:
            return TreeNode(val)
        a=root
        while a:
            if a.val>val:
                if a.left:
                    a=a.left
                else:
                    a.left=TreeNode(val)
                    break
            elif a.val<val:
                if a.right:
                    a=a.right
                else:
                    a.right=TreeNode(val)
                    break
        return root
