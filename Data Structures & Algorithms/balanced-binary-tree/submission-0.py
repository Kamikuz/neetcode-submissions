# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        stack = []
        node = root
        last = None
        deps = defaultdict(int)

        while stack or node:
            if node: # add left side
                stack.append(node)
                node = node.left
            else:
                node = stack[-1]
                if not node.right or last == node.right:
                    stack.pop()
                    left = deps[node.left]
                    right = deps[node.right]

                    if abs(left - right) > 1:
                        return False
                    
                    deps[node] = 1 + max(left, right)
                    last = node
                    node = None
                else: #right side
                    node = node.right
        return True
