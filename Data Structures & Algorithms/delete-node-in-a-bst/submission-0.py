# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], value: int) -> Optional[TreeNode]:
        if root is None: 
            return root
        elif root.val > value:
            root.left = self.deleteNode(root.left, value)
        elif root.val < value:
            root.right = self.deleteNode(root.right, value)
        else:
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left
            successor = root.right
            while successor.left:
                successor = successor.left
            root.val = successor.val
            root.right = self.deleteNode(root.right, successor.val)
        return root