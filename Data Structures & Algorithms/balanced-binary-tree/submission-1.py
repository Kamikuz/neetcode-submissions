# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def check_balance(node):
            if not node:
                return True, 0
            bal_l, left = check_balance(node.left)
            bal_r, right = check_balance(node.right)
            return bal_l and bal_r and abs(left - right) <= 1, 1 + max(left, right)
        
        return check_balance(root)[0]