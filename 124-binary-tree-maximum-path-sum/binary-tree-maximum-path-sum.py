# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        res = float('-inf')
        memo = {}
        def dfs(node):
            if not node:
                return float('-inf')
            if node in memo:
                return memo[node]
            nonlocal res
            left = dfs(node.left)
            right = dfs(node.right)
            # We have to pick at least one node because empty paths are not allowed.
            best = max(max(left, 0) + node.val + max(right, 0), left, right)
            # Memoize the best path we can pick that starts or goes through this node
            # and its children. Cannot be an empty path
            memo[node] = best
            res = max(res, best)
            return max(max(left, 0) + node.val, max(right, 0) + node.val)
        dfs(root)
        return res