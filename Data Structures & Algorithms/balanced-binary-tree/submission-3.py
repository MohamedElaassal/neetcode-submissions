# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, left=None):
#         self.val = val
#         self.left = left
#         self.right = right
def depth(r: Optional[TreeNode]):
    if not r:
        return 0
    return 1 + max(depth(r.left), depth(r.right))

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root: 
            return True
        right = depth(root.right)
        left = depth(root.left)    
        if abs(right - left) > 1:
            return False
        return self.isBalanced(root.left) and self.isBalanced(root.right)             