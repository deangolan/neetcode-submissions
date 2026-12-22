# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        def dfs(n, node):
            if node.left and node.right:
                return dfs(n * 10 + node.val, node.left) + dfs(n * 10 + node.val, node.right)
            elif node.left:
                return dfs(n * 10 + node.val, node.left)
            elif node.right:
                return dfs(n * 10 + node.val, node.right)
            else:
                return n * 10 + node.val
        return dfs(0, root)