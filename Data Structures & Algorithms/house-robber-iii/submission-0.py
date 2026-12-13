# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        
        memo = {}

        def dfs(isRob, root):

            if root is None:
                return 0
            if (root, isRob) in memo:
                return memo[(root, isRob)]
                
            dont_take = dfs(not isRob, root.left) + dfs(not isRob, root.right)
            take = dfs(isRob, root.right) + dfs(isRob, root.left)

            memo[(root, isRob)] = max(dont_take + root.val, take) if isRob else max(take, dont_take)
            return memo[(root, isRob)]
            
        return max(dfs(False, root), dfs(True, root))