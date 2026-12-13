# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        res = float('-inf')
        def dfs(node):
            if not node:
                return 0
            nonlocal res
            left = dfs(node.left)
            right = dfs(node.right)
            # We have to pick at least one node because empty paths are not allowed.
            best = max(left, 0) + node.val + max(right, 0)
            # Memoize the best path we can pick that starts or goes through this node
            # and its children. Cannot be an empty path
            res = max(res, best)
            return node.val + max(left, right, 0)
        dfs(root)
        return res