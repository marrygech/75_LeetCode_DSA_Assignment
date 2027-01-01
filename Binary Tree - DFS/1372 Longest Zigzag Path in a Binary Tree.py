class TreeNode:
     def __init__(self, val=0, left=None, right=None):
         self.val = val
         self.left = left
         self.right = right
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        long = 0
        def dfs(node: Optional[TreeNode], left: int, right: int) -> None:
            nonlocal long
            if not node:
                return
            long = max(long, left, right)
            dfs(node.left,right + 1, 0)
            dfs(node.right, 0, left + 1)
        dfs(root, 0, 0)
        return long
