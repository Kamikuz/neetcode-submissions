# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def swap(self, node: TreeNode):
        if not node:
            return None
        
        node.right, node.left = node.left, node.right

        self.swap(node.left)
        self.swap(node.right)

        return node

    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        return self.swap(root)