
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        
        #To traverse through the nodes
        def dfs(node):
            if node is None:
                return
            
            temp = node.right
            node.right = node.left
            node.left = temp
            dfs(node.right)
            dfs(node.left)

        dfs(root)

        return root


        


        