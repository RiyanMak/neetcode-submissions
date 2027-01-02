# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        def dfs(node):
            if node.right == None and node.left == None:
                return 1
            elif node.right and node.left == None:
                return 1 + dfs(node.right)
            elif node.left and node.right == None:
                return 1 + dfs(node.left)
            else:
                return max(1 + dfs(node.right), 1 + dfs(node.left))
    
        count = dfs(root)

        return count

        