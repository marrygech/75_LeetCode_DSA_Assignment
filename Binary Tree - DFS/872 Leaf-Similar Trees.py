class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        def leaves(n):
            if not n:
                return []
            return leaves(n.left) + leaves(n.right) or [n.val]
        return leaves(root1) == leaves(root2)        
