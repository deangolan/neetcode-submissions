# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        def dfs(node, total):
            if not node:
                return 0
            
            total = total * 10 + node.val

            # We have to stop and return total when we would make a call None and always return 0.
            if not node.left and not node.right:
                return total

            return dfs(node.left, total) + dfs(node.right, total)
        return dfs(root, 0)